/* LuHm manifest pass — JavaScript counterpart (Node, stdlib only).
 *
 * The identical pass the Python module speaks (mirror/manifest_pass.py,
 * schema luhm.manifest/1): a manifest is a small JSON object carried as
 * standard Base64 of its canonical UTF-8 encoding (sorted keys, compact
 * separators), digest-verified on decode, aligned to the SQL source of
 * truth by pointers + sigHex only. A manifest written by this module is
 * byte-identical in form to one written by the Python module, and each
 * decodes the other's wire — proven by test_cross_impl.py.
 *
 * Library posture (substrate alignment, PLUGIN-SYSTEM.md): this file is
 * a plain, dependency-free module in the LuHm-OS JavaScript library
 * pattern — it loads as CommonJS under npm (`require`) and as a browser
 * global (`window.LuhmManifestPass`) under a CDN-style script tag.
 * Digest work uses node:crypto where present; in a bare browser the
 * functions throw a clear error, because SubtleCrypto is async-only and
 * the pass is a synchronous contract — browser-side verification is the
 * node servlet layer's job.
 *
 * CLI:
 *   node manifest_pass.js encode <manifest.json> <wire.txt>
 *   node manifest_pass.js decode <wire.txt> <manifest.json>
 *   node manifest_pass.js verify <wire.txt>        (prints the digest)
 */
(function (global) {
  "use strict";

  var SCHEMA = "luhm.manifest/1";
  var HEX_RE = /^[0-9a-f]+$/;
  var SHA256_RE = /^[0-9a-f]{64}$/;
  var REF_SCHEMES = ["git:", "drive:", "vm:", "https:"];

  function ManifestError(message) {
    this.name = "ManifestError";
    this.message = message;
  }
  ManifestError.prototype = Object.create(Error.prototype);

  function sha256Hex(text) {
    var crypto;
    try {
      crypto = require("node:crypto");
    } catch (e) {
      throw new ManifestError(
        "node:crypto unavailable — the pass verifies on the node layer"
      );
    }
    return crypto.createHash("sha256").update(text, "utf8").digest("hex");
  }

  /* Canonical JSON: recursively sorted keys, compact separators —
   * byte-identical to Python json.dumps(sort_keys=True,
   * separators=(",", ":"), ensure_ascii=False) for manifest data. */
  function canonical(obj) {
    if (obj === null || typeof obj !== "object") return JSON.stringify(obj);
    if (Array.isArray(obj)) {
      return "[" + obj.map(canonical).join(",") + "]";
    }
    var keys = Object.keys(obj).sort();
    return (
      "{" +
      keys.map(function (k) { return JSON.stringify(k) + ":" + canonical(obj[k]); }).join(",") +
      "}"
    );
  }

  function digest(body) {
    return sha256Hex(canonical(body));
  }

  function checkSigHex(value, where) {
    if (
      typeof value !== "string" ||
      value.length < 64 ||
      value.length % 2 !== 0 ||
      !HEX_RE.test(value)
    ) {
      throw new ManifestError(
        where + ": sigHex must be lowercase hex, even length >= 64 chars"
      );
    }
  }

  function validateManifest(m) {
    if (m === null || typeof m !== "object" || Array.isArray(m)) {
      throw new ManifestError("manifest must be a JSON object");
    }
    if (m.schema !== SCHEMA) {
      throw new ManifestError("schema must be " + JSON.stringify(SCHEMA));
    }
    ["seat", "task"].forEach(function (field) {
      if (typeof m[field] !== "string" || !m[field].trim()) {
        throw new ManifestError(field + " must be a non-empty string");
      }
    });
    if (!Array.isArray(m.sot_pointers)) {
      throw new ManifestError("sot_pointers must be a list");
    }
    m.sot_pointers.forEach(function (p, i) {
      if (p === null || typeof p !== "object" || typeof p.ref !== "string" || !p.ref) {
        throw new ManifestError("sot_pointers[" + i + "].ref must be a non-empty string");
      }
      checkSigHex(p.sigHex, "sot_pointers[" + i + "]");
    });
    if (!Array.isArray(m.payload_refs)) {
      throw new ManifestError("payload_refs must be a list");
    }
    m.payload_refs.forEach(function (r, i) {
      if (r === null || typeof r !== "object" || typeof r.name !== "string" || !r.name) {
        throw new ManifestError("payload_refs[" + i + "].name must be a non-empty string");
      }
      var ok = typeof r.ref === "string" &&
        REF_SCHEMES.some(function (s) { return r.ref.indexOf(s) === 0; });
      if (!ok) {
        throw new ManifestError(
          "payload_refs[" + i + "].ref must start with one of " + REF_SCHEMES.join(", ")
        );
      }
      if ("sha256" in r && !SHA256_RE.test(String(r.sha256))) {
        throw new ManifestError("payload_refs[" + i + "].sha256 must be 64 lowercase hex");
      }
    });
    if (typeof m.sha256 !== "string" || !SHA256_RE.test(m.sha256)) {
      throw new ManifestError("sha256 must be 64 lowercase hex");
    }
    var body = {};
    Object.keys(m).forEach(function (k) { if (k !== "sha256") body[k] = m[k]; });
    if (digest(body) !== m.sha256) {
      throw new ManifestError("sha256 digest mismatch — manifest was altered in transit");
    }
    return m;
  }

  function buildManifest(fields) {
    var body = {
      schema: SCHEMA,
      seat: fields.seat,
      task: fields.task,
      sot_pointers: fields.sot_pointers || [],
      payload_refs: fields.payload_refs || [],
    };
    if (fields.ts !== undefined && fields.ts !== null) body.ts = fields.ts;
    var manifest = {};
    Object.keys(body).forEach(function (k) { manifest[k] = body[k]; });
    manifest.sha256 = digest(body);
    return validateManifest(manifest);
  }

  function encode(manifest) {
    validateManifest(manifest);
    return Buffer.from(canonical(manifest), "utf8").toString("base64");
  }

  function decode(transport) {
    if (typeof transport !== "string") {
      throw new ManifestError("transport must be a Base64 string");
    }
    var raw;
    try {
      raw = Buffer.from(transport, "base64");
      // Buffer's base64 is lenient; re-encode to prove the wire was clean.
      if (raw.toString("base64").replace(/=+$/, "") !==
          transport.replace(/=+$/, "")) {
        throw new Error("dirty base64");
      }
    } catch (e) {
      throw new ManifestError("transport is not valid Base64: " + e.message);
    }
    var obj;
    try {
      obj = JSON.parse(raw.toString("utf8"));
    } catch (e) {
      throw new ManifestError("transport does not carry a JSON manifest: " + e.message);
    }
    return validateManifest(obj);
  }

  var api = {
    SCHEMA: SCHEMA,
    ManifestError: ManifestError,
    canonical: canonical,
    buildManifest: buildManifest,
    validateManifest: validateManifest,
    encode: encode,
    decode: decode,
  };

  if (typeof module !== "undefined" && module.exports) module.exports = api;
  global.LuhmManifestPass = api;

  if (typeof require !== "undefined" && typeof module !== "undefined" &&
      require.main === module) {
    var fs = require("node:fs");
    var cmd = process.argv[2];
    try {
      if (cmd === "encode") {
        var m = JSON.parse(fs.readFileSync(process.argv[3], "utf8"));
        fs.writeFileSync(process.argv[4], encode(m) + "\n");
      } else if (cmd === "decode") {
        var wire = fs.readFileSync(process.argv[3], "utf8").trim();
        fs.writeFileSync(process.argv[4], JSON.stringify(decode(wire), null, 2) + "\n");
      } else if (cmd === "verify") {
        var w2 = fs.readFileSync(process.argv[3], "utf8").trim();
        console.log(decode(w2).sha256);
      } else {
        console.error("usage: encode|decode|verify <in> [out]");
        process.exit(2);
      }
    } catch (e) {
      console.error(e.name + ": " + e.message);
      process.exit(1);
    }
  }
})(typeof window !== "undefined" ? window : globalThis);
