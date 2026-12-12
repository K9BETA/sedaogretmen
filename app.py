from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import os

DURUM = "NORMAL"

class AtolyeHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        global DURUM

        if self.path == "/TETIKLE":
            DURUM = "SALDIRI"
            self.send_response(200)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.end_headers()
            self.wfile.write(b"SALDIRI MODU AKTIF")
            return

        if self.path == "/NORMAL":
            DURUM = "NORMAL"
            self.send_response(200)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.end_headers()
            self.wfile.write(b"NORMAL MODA DONULDU")
            return

        if self.path == "/COKERT":
            DURUM = "COKTU"
            self.send_response(200)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.end_headers()
            self.wfile.write(b"COKERTME SINYALI GONDERILDI")
            return

        if self.path == "/durum":
            self.send_response(200)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.end_headers()
            self.wfile.write(DURUM.encode("utf-8"))
            return

        try:
            with open("index.html", "rb") as f:
                icerik = f.read()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(icerik)
        except FileNotFoundError:
            self.send_response(404)
            self.end_headers()
            self.wfile.write(b"index.html bulunamadi")

    def log_message(self, format, *args):
        pass

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    sunucu = ThreadingHTTPServer(("0.0.0.0", port), AtolyeHandler)
    print(f"Sunucu {port} portunda baslatildi...")
    sunucu.serve_forever()