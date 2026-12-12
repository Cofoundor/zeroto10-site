"""Serve this checkout over http on a free local port for the tests (11 Dec 2026).

The pages link home as "./" (one address for the homepage, SEO T6). Opened from disk, "./" is a
folder listing, so the tests load the site the way a host serves it.
    ORIGIN = serve(base)  ->  "http://127.0.0.1:<port>"
"""
import functools, http.server, threading


class _Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def serve(base):
    h = functools.partial(_Quiet, directory=str(base))
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), h)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return f"http://127.0.0.1:{srv.server_address[1]}"
