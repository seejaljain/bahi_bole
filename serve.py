"""One command to run Bahi Bole:  python serve.py
Internet is needed only the FIRST time (to fetch the offline speech model). After that it works with internet switched off.
Opens http://localhost:8000/Bahi_Bole.html automatically."""
import http.server, socketserver, webbrowser, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import download_model as dm
if not dm.have_all():
    print("Offline speech model not found. Trying to download it (internet needed once)...")
    try:
        for n in dm.FILES: dm.get(n)
    except Exception as e:
        print("Could not download now (%s). The app still works; run this again when online to enable the offline mic." % e)
class H(http.server.SimpleHTTPRequestHandler):
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map, ".mjs": "text/javascript", ".wasm": "application/wasm", ".onnx": "application/octet-stream"}
    def end_headers(self): self.send_header("Cache-Control", "no-cache"); super().end_headers()
PORT = 8000
with socketserver.TCPServer(("127.0.0.1", PORT), H) as srv:
    url = "http://localhost:%d/Bahi_Bole.html" % PORT
    print("Bahi Bole running at", url, "(Ctrl+C to stop)"); webbrowser.open(url)
    try: srv.serve_forever()
    except KeyboardInterrupt: pass
