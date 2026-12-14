import http.server
import os
import socketserver

PORT = 80
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

class HarmanMirrorHandler(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, path):
        # Strip query strings and leading slash
        clean_path = path.split("?", 1)[0].split("#", 1)[0].lstrip("/")
        host = self.headers.get("Host", "").lower().split(":")[0]

        # Route lexiconpro.com requests into the https://lexiconpro.com subfolder
        if "lexiconpro.com" in host:
            candidate = os.path.join(BASE_DIR, "https://lexiconpro.com", clean_path)
            if os.path.exists(candidate):
                return candidate

        # Default (including digitech.com) serves from BASE_DIR (e.g. updater/common/config/UpdateTargets.xml)
        return os.path.join(BASE_DIR, clean_path)

if __name__ == "__main__":
    print(f"Starting Harman Legacy Updater Mirror on port {PORT}...")
    print(f"Serving root: {BASE_DIR}")
    print("Press Ctrl+C to stop.\n")
    try:
        with socketserver.TCPServer(("127.0.0.1", PORT), HarmanMirrorHandler) as httpd:
            httpd.serve_forever()
    except OSError as e:
        print(f"\n[ERROR] Could not bind to port {PORT}: {e}")
        print("  - On Windows, check if another service (like IIS / http.sys) is holding port 80:")
        print("    Run: netstat -ano | findstr :80")
        print("  - On macOS/Linux, run: sudo python3 serve.py")
