#!/usr/bin/env python3
"""Pirate Daddy Studios phone system — MariaDB admin CLI.

Standing law: Python-mutated admin, no phpMyAdmin. This CLI is the
only sanctioned hand that touches the pds_phone store.

Canon rules baked in:
  * NEVER accepts, stores, or prints a raw password or secret.
    Local password auth takes a PRE-HASHED Argon2id verifier
    (--verifier) produced caller-side; the raw password never
    transits this tool or the database.
  * The DSN comes from the environment (PDS_PHONE_DSN), never from
    a file in this repo and never from a command-line argument
    (argv leaks into process lists and shell history).
  * Sessions and bindings are sigHex pointers, not credentials.

Usage:
  export PDS_PHONE_DSN="mysql://pds_admin@127.0.0.1/pds_phone"
  python3 admin.py add-user --username nicole \
      --display-name "Nicole Buzynski" --lane studios \
      --email nicole@piratedaddystudios.games
  python3 admin.py assign-extension --username nicole \
      --extension 102 --context studios \
      --sip-uri sip:nicole@sip.linphone.org
  python3 admin.py link-identity --username geoffrey \
      --provider google --subject <provider-subject-id>
  python3 admin.py list [--lane studios]

Requires: pymysql (pip). The DSN's password portion, if any, is
supplied by the operator's environment from the Secure Vault at
runtime — it is never written down here.
"""

from __future__ import annotations

import argparse
import os
import sys

SENTRY_RANK = {"google": 1, "github": 2, "meta": 3, "apple": 4}
# Sentry order is standing law: Google -> GitHub -> Meta -> Apple.


def connect():
    """Open a MariaDB connection from the env DSN. Skeleton-grade:
    parses a mysql:// URL; swap in a DSN parser if the deploy's
    driver wants one. Fails closed if the DSN is absent."""
    dsn = os.environ.get("PDS_PHONE_DSN")
    if not dsn:
        sys.exit("PDS_PHONE_DSN is not set — refusing to guess a database.")
    try:
        import pymysql
    except ImportError:
        sys.exit("pymysql is not installed (pip install pymysql).")
    from urllib.parse import urlparse, unquote

    u = urlparse(dsn)
    return pymysql.connect(
        host=u.hostname or "127.0.0.1",
        port=u.port or 3306,
        user=unquote(u.username or ""),
        password=unquote(u.password or ""),
        database=(u.path or "/pds_phone").lstrip("/"),
        charset="utf8mb4",
        autocommit=False,
    )


def cmd_add_user(args) -> None:
    conn = connect()
    try:
        with conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO users (username, display_name, lane_id, email,
                                   password_verifier, vault_pointer)
                VALUES (%s, %s,
                        (SELECT id FROM lanes WHERE slug = %s),
                        %s, %s, %s)
                """,
                (
                    args.username,
                    args.display_name,
                    args.lane,
                    args.email,
                    # A pre-hashed Argon2id VERIFIER or None. This is
                    # the only password-shaped thing this tool will
                    # ever touch, and it is not a password.
                    args.verifier,
                    args.vault_pointer,
                ),
            )
        conn.commit()
        print(f"user created: {args.username}")
    finally:
        conn.close()


def cmd_assign_extension(args) -> None:
    conn = connect()
    try:
        with conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO extensions (user_id, extension, context,
                                        sip_uri, greeting_pointer)
                VALUES ((SELECT id FROM users WHERE username = %s),
                        %s, %s, %s, %s)
                ON DUPLICATE KEY UPDATE
                    user_id = VALUES(user_id),
                    context = VALUES(context),
                    sip_uri = VALUES(sip_uri),
                    greeting_pointer = VALUES(greeting_pointer)
                """,
                (
                    args.username,
                    args.extension,
                    args.context,
                    args.sip_uri,
                    args.greeting_pointer,
                ),
            )
        conn.commit()
        print(f"extension {args.extension} -> {args.username} [{args.context}]")
    finally:
        conn.close()


def cmd_link_identity(args) -> None:
    conn = connect()
    try:
        with conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO identities (user_id, provider,
                                        provider_subject, sentry_rank)
                VALUES ((SELECT id FROM users WHERE username = %s),
                        %s, %s, %s)
                """,
                (
                    args.username,
                    args.provider,
                    args.subject,
                    SENTRY_RANK[args.provider],
                ),
            )
        conn.commit()
        print(
            f"identity linked: {args.username} <- {args.provider} "
            f"(sentry rank {SENTRY_RANK[args.provider]})"
        )
    finally:
        conn.close()


def cmd_list(args) -> None:
    conn = connect()
    try:
        with conn.cursor() as cur:
            sql = """
                SELECT u.username, u.display_name, l.slug AS lane,
                       u.email, e.extension, e.context, e.sip_uri
                FROM users u
                LEFT JOIN lanes l     ON l.id = u.lane_id
                LEFT JOIN extensions e ON e.user_id = u.id
            """
            params: tuple = ()
            if args.lane:
                sql += " WHERE l.slug = %s"
                params = (args.lane,)
            sql += " ORDER BY e.extension IS NULL, e.extension, u.username"
            cur.execute(sql, params)
            rows = cur.fetchall()
        if not rows:
            print("(no users)")
            return
        for username, display, lane, email, ext, ctx, sip in rows:
            print(
                f"{ext or '  -'}  {username:<12} {display or '':<22} "
                f"lane={lane or '-':<8} ctx={ctx or '-':<8} "
                f"email={email or '-'}  sip={sip or '-'}"
            )
    finally:
        conn.close()


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="admin.py",
        description="PDS phone system — MariaDB admin (pointers + sigHex only).",
    )
    sub = p.add_subparsers(dest="command", required=True)

    a = sub.add_parser("add-user", help="create a user seat")
    a.add_argument("--username", required=True)
    a.add_argument("--display-name", required=True)
    a.add_argument("--lane", default="studios",
                   choices=["studios", "film", "third"])
    a.add_argument("--email")
    a.add_argument("--verifier",
                   help="pre-hashed Argon2id verifier — NEVER a raw password")
    a.add_argument("--vault-pointer",
                   help="Secure Vault item reference (a pointer, not a secret)")
    a.set_defaults(func=cmd_add_user)

    e = sub.add_parser("assign-extension", help="give a user a PBX extension")
    e.add_argument("--username", required=True)
    e.add_argument("--extension", required=True)
    e.add_argument("--context", default="studios",
                   choices=["studios", "film"])
    e.add_argument("--sip-uri")
    e.add_argument("--greeting-pointer",
                   help="path to the seat's greeting audio file")
    e.set_defaults(func=cmd_assign_extension)

    i = sub.add_parser("link-identity", help="link a sentry identity (Google/GitHub/Meta/Apple)")
    i.add_argument("--username", required=True)
    i.add_argument("--provider", required=True, choices=list(SENTRY_RANK))
    i.add_argument("--subject", required=True,
                   help="the provider's subject id for this user (an identifier, not a credential)")
    i.set_defaults(func=cmd_link_identity)

    li = sub.add_parser("list", help="list users, lanes, extensions")
    li.add_argument("--lane", choices=["studios", "film", "third"])
    li.set_defaults(func=cmd_list)

    return p


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    args.func(args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
