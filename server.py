import http.server
import socketserver
import os
import webbrowser

PORT = 8081

os.chdir(os.path.dirname(os.path.abspath(__file__)))


class Handler(http.server.SimpleHTTPRequestHandler):
    extensions_map = {
        **http.server.SimpleHTTPRequestHandler.extensions_map,
        '.html': 'text/html; charset=utf-8',
    }

    def do_GET(self):
        # Redirect / to index.html
        if self.path == '/' or self.path == '':
            self.path = '/index.html'
        return super().do_GET()


class ReusableTCPServer(socketserver.TCPServer):
    allow_reuse_address = True


try:
    with ReusableTCPServer(("", PORT), Handler) as httpd:
        url = f"http://localhost:{PORT}"
        print("")
        print("  ======================================")
        print("       UniMemory AI")
        print(f"       已启动 -> {url}")
        print("       按 Ctrl+C 关闭")
        print("  ======================================")
        print("")
        webbrowser.open(url)
        httpd.serve_forever()
except OSError as e:
    if e.errno == 10048 or "Address already in use" in str(e):
        print(f"\n  端口 {PORT} 已被占用。")
        print(f"  请在浏览器中访问 http://localhost:{PORT}")
        webbrowser.open(f"http://localhost:{PORT}")
    else:
        raise
except KeyboardInterrupt:
    print("\n  已关闭。\n")
