"""Exercise each Python page against a local ASGI app or the built static site."""

import socket
import subprocess
import sys
from contextlib import contextmanager
from pathlib import Path
from threading import Thread

import uvicorn
from starlette.staticfiles import StaticFiles

from spaday_magicui import example, gallery


@contextmanager
def serve(app):
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        sock.listen()
        server = uvicorn.Server(uvicorn.Config(app, log_level="error", lifespan="off"))
        thread = Thread(target=server.run, kwargs={"sockets": [sock]})
        thread.start()
        try:
            yield f"http://127.0.0.1:{sock.getsockname()[1]}/"
        finally:
            server.should_exit = True
            thread.join()


if __name__ == "__main__":
    static = StaticFiles(directory="dist/lite", html=True) if "--lite" in sys.argv else None
    for app, query in ((example.app, ""), (gallery.app, "?example=gallery")):
        with serve(static or app) as base:
            subprocess.run([sys.executable, str(Path(__file__).with_name("browser.py")), base + query], check=True)
