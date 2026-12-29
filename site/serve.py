#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Past & Pieces · 本地预览服务 Local preview server.

Usage:
  python site/serve.py            # rebuild (optional), serve on http://127.0.0.1:8765 and open browser
  python site/serve.py --no-open  # serve only
  python site/serve.py --port 9000
"""
import argparse
import functools
import http.server
import socketserver
import subprocess
import sys
import threading
import webbrowser
from pathlib import Path

SITE = Path(__file__).resolve().parent


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--no-open", action="store_true")
    ap.add_argument("--no-build", action="store_true", help="skip rebuild before serving")
    args = ap.parse_args()

    if not args.no_build:
        try:
            subprocess.check_call([sys.executable, str(SITE / "build.py")])
        except Exception as exc:  # noqa: BLE001
            print("[warn] build failed, serving existing files:", exc, file=sys.stderr)

    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(SITE))

    class Server(socketserver.ThreadingMixIn, http.server.HTTPServer):
        allow_reuse_address = True

    url = f"http://127.0.0.1:{args.port}/index.html"
    with Server(("127.0.0.1", args.port), handler) as httpd:
        print(f"serving {SITE} at {url}   (Ctrl+C to stop)")
        if not args.no_open:
            threading.Timer(0.6, lambda: webbrowser.open(url)).start()
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nstopped")


if __name__ == "__main__":
    main()
