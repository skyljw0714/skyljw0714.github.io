from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
FILES = {
    "index.html", "members.html", "group.html", "contact.html", "research.html",
    "publications.html", "site.css", "menu.js", "framework.webp",
    "jaewoong-lee.jpg", "sejong-university.webp",
}

class Site(SimpleHTTPRequestHandler):
    def send_head(self):
        path = urlsplit(self.path).path
        name = "index.html" if path == "/" else path[1:]
        if name not in FILES or (ROOT / name).is_symlink():
            self.send_error(404)
            return None
        self.path = "/" + name
        return super().send_head()

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def translate_path(self, path):
        return str(ROOT / path[1:])

if __name__ == "__main__":
    ThreadingHTTPServer(("127.0.0.1", 8000), Site).serve_forever()
