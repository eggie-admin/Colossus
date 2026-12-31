# FQDN showcase — notes

*Wed Dec 30, 2026 (stack-completion pass). The notes for the showcase
live here, in GitHub — the repo is the notes' home (the Professor's
alignment, 22:54 EST). The page itself is
[`index.html`](index.html) in this folder.*

## What it is

The apex FQDN page (`piratedaddystudios.games`): a **simple static
embed system** — his latest Spotify, his latest Instagram post, his
latest art piece, in three panels, nothing else. It is the public
face of the reverse topology: the one vhost on the node that answers
the whole internet (see the topology map at the top of
[`../nginx-lane.conf.template`](../nginx-lane.conf.template)).
NGINX serves it from `/srv/luhm/showcase` on the node; there is no
application behind it, no database, no session — a file.

Deploy = render nothing, just copy:

```sh
cp mirror/deploy/showcase/index.html /srv/luhm/showcase/index.html
```

(bootstrap-lane.sh creates the directory; the page's `no-cache`
header in the NGINX template means a copied update shows on the next
load.)

## How each embed updates

| Slot | What it shows | How it changes |
|---|---|---|
| **Now Playing** (Spotify) | The Pirate Daddy Radio embed — default channel `all-vibes` (`6s4oqg37MKeqMnRXtGTEbP`) | The playlist's *contents* update on Spotify; the embed follows on its own. To feature a different channel, swap the playlist ID in the iframe `src` — the channel list is commented into Slot 1 of the HTML and recorded in the Pirate Daddy Radio Toy Space (`space.json`). |
| **Latest Post** (Instagram) | The newest @eggiebagelface post, via Instagram's official embed | Instagram offers no "latest post" embed, so the permalink is pasted in: replace both `__INSTAGRAM_POST_URL__` placeholders with the new post's `https://www.instagram.com/p/…/` URL. By hand today (one minute); a future bot rewrites exactly this slot. |
| **Latest Piece** (art) | The newest public art piece — image, title, link | Replace `__LATEST_ART_IMAGE__`, `__LATEST_ART_TITLE__`, `__LATEST_ART_LINK__`. Public-lane work only: nothing crosses from the private lane to this page, ever (runbook, "The private / public split"). |

## Rules that bind this page

- **Static only.** No scripts of ours, no tracking, no build step.
  The only JavaScript on the page is the platforms' own embed code.
- **Percent layout.** All sizing is % / vw / vh — the percent-only
  layout law. No hard-pixel layout values.
- **Minimal chrome.** Header, three panels, one footer line. If a
  slot has nothing current, it still shows the last thing — the page
  never goes blank and never apologizes.
- **Public by design.** Everything embedded is already public on its
  home platform. The private vhosts (`stream.`, `gen.`, `genapi.`,
  `term.`) stay source-gated; this page is not a door to them and
  links to none of them.
