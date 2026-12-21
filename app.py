"""Local-only web server for PDF Tools. Run: python app.py."""
import argparse
import base64
import json
import threading
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from pdf_tools import transform

ROOT = Path(__file__).resolve().parent / "web"
MAX_BODY = 145 * 1024 * 1024
ASSETS = {"/": ("index.html", "text/html; charset=utf-8"),
          "/styles.css": ("styles.css", "text/css; charset=utf-8"),
          "/app.js": ("app.js", "text/javascript; charset=utf-8")}
class Handler(BaseHTTPRequestHandler):
    def _send(self, status, data, mime, headers=None):
        self.send_response(status)
        self.send_header("Content-Type", mime)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("Content-Security-Policy", "default-src 'self'; object-src 'self' blob:; frame-src 'self' blob:; style-src 'self'; img-src 'self' data: blob:; script-src 'self'; connect-src 'self'; frame-ancestors 'none'")
        for k,v in (headers or {}).items():
            self.send_header(k,v)
        self.end_headers()
        self.wfile.write(data)
    def _error(self, code, status=400):
        self._send(status, json.dumps({"error": code}).encode(), "application/json")
    def _local(self):
        host = self.headers.get("Host", "")
        return host in (f"127.0.0.1:{self.server.server_port}", f"localhost:{self.server.server_port}")
    def do_GET(self):
        if not self._local():
            return self._error("forbidden", 403)
        if self.path not in ASSETS:
            return self._error("not_found", 404)
        filename, mime = ASSETS[self.path]
        self._send(200, (ROOT / filename).read_bytes(), mime)
    def do_POST(self):
        if not self._local() or self.headers.get("Origin") not in (f"http://127.0.0.1:{self.server.server_port}", f"http://localhost:{self.server.server_port}"):
            return self._error("forbidden", 403)
        if self.path != "/api/transform":
            return self._error("not_found", 404)
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if not 0 < length <= MAX_BODY:
                return self._error("size_limit", 413)
            if self.headers.get_content_type() != "application/json":
                return self._error("invalid_input", 415)
            data = json.loads(self.rfile.read(length))
            files = [base64.b64decode(f, validate=True) for f in data["files"]]
            if len(files) > 30 or sum(map(len,files)) > 100*1024*1024:
                return self._error("size_limit", 413)
            result, count = transform(data["operation"], files, data.get("options"))
            self._send(200, result, "application/pdf", {"X-Page-Count": str(count), "Content-Disposition": 'attachment; filename="pdf-tools-result.pdf"'})
        except ValueError as e:
            code = str(e)
            allowed = {"encrypted", "page_limit", "invalid_range", "invalid_margin", "invalid_crop", "invalid_paper", "invalid_layout", "invalid_operation", "file_count", "user_unit"}
            self._error(code if code in allowed else "invalid_pdf")
        except Exception:
            self._error("invalid_pdf")
def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--no-browser", action="store_true")
    args = parser.parse_args()
    server = ThreadingHTTPServer(("127.0.0.1", args.port), Handler)
    url = f"http://127.0.0.1:{server.server_port}"
    print(f"PDF Tools: {url} | Ctrl+C to stop", flush=True)
    if not args.no_browser:
        threading.Timer(.3, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
if __name__ == "__main__":
    main()
