#!/usr/bin/env python3
"""LuHm Mirror — custom stream server (skeleton).

Serves the Pirate Daddy Studios widget toys as our own custom stream:
the same content the proprietary app surfaces, delivered from our side.

Stdlib only. No dependencies, no build step.

Layout it expects (see ../deploy/node-layout.md):
    <content-root>/           <- the stream root (default: this repo's widgets/)
        index.html            <- generated hub if absent (see HUB below)
        dice-3d.html
        task-list.html
        task-list-mini.html

Usage:
    python3 stream_server.py [--port 8787] [--root /path/to/widgets]

The toys expect a `hatchWidget` bridge (getState/setState). In the app that
bridge is the harness; on our stream the hub page injects a localStorage-backed
shim before loading a toy, the same contract the LuHm Shell APK uses.
"""

import argparse
import http.server
import io
import os
import functools

HUB = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>LuHm Mirror — Toy Stream</title>
<style>
  html,body{margin:0;background:#0a0a0f;color:#e8d9a0;font-family:Georgia,serif}
  main{max-width:640px;margin:0 auto;padding:8vh 6vw}
  h1{font-size:1.6rem;letter-spacing:.08em;border-bottom:1px solid #6b5a1e;padding-bottom:.5rem}
  a{display:block;color:#e8d9a0;text-decoration:none;border:1px solid #6b5a1e;
     padding:1rem;margin:.8rem 0;background:rgba(255,215,0,.04)}
  a:hover{background:rgba(255,215,0,.12)}
  small{color:#9a8a55}
</style></head><body><main>
<h1>LUHM MIRROR</h1>
<p><small>Our stream. Our iron. The toys, served from this side.</small></p>
<a href="/dice-3d.html">Boss Dice — the white d20</a>
<a href="/task-list.html">Task List — the handwritten sheet</a>
<a href="/task-list-mini.html">Task List Mini — the glance</a>
</main></body></html>
"""

SHIM = """<script>
/* hatchWidget contract shim: localStorage-backed, per-toy keys.
   Injected ahead of the toy so the toy files stay byte-for-byte sealed. */
window.hatchWidget = window.hatchWidget || (function(){
  var key = 'luhm-mirror:' + location.pathname;
  return {
    getState: function(defaults){
      try { var s = localStorage.getItem(key); if (s) return JSON.parse(s); } catch(e){}
      return defaults;
    },
    setState: function(next){
      try { localStorage.setItem(key, JSON.stringify(next)); } catch(e){}
      document.dispatchEvent(new CustomEvent('hatch-widget-state', {detail:{state:next}}));
    }
  };
})();
</script>
"""


class StreamHandler(http.server.SimpleHTTPRequestHandler):
    """Serves the hub at / and injects the shim into toy HTML."""

    def send_head(self):
        if self.path in ("/", "/index.html"):
            return self._serve_bytes(HUB.encode("utf-8"))
        # HTML toys: read, inject the bridge shim if the toy expects one,
        # and serve from memory so Content-Length matches the bytes sent.
        path = self.translate_path(self.path)
        if self.path.endswith(".html") and os.path.isfile(path):
            with open(path, "rb") as f:
                text = f.read().decode("utf-8", "replace")
            if "hatchWidget" in text and "window.hatchWidget =" not in text \
                    and "window.hatchWidget=" not in text:
                if "<head>" in text:
                    text = text.replace("<head>", "<head>" + SHIM, 1)
                else:
                    text = SHIM + text
            return self._serve_bytes(text.encode("utf-8"))
        return super().send_head()

    def _serve_bytes(self, body):
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        return io.BytesIO(body)

    def log_message(self, fmt, *args):
        pass  # quiet by default; the mirror does not narrate


def main():
    ap = argparse.ArgumentParser(description="LuHm Mirror stream server")
    ap.add_argument("--port", type=int, default=int(os.environ.get("MIRROR_PORT", "8787")))
    ap.add_argument("--root", default=os.environ.get(
        "MIRROR_CONTENT_ROOT",
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "widgets")))
    args = ap.parse_args()
    root = os.path.normpath(args.root)
    handler = functools.partial(StreamHandler, directory=root)
    with http.server.ThreadingHTTPServer(("0.0.0.0", args.port), handler) as srv:
        print(f"LuHm Mirror stream on :{args.port} serving {root}")
        srv.serve_forever()


if __name__ == "__main__":
    main()
