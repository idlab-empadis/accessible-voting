#! /usr/bin/python

from http.server import SimpleHTTPRequestHandler, HTTPServer

hostname = "localhost"
port = 8000

class MyHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        return super().do_GET()

if __name__ == "__main__":
    webServer = HTTPServer((hostname, port), MyHandler)
    try:
        webServer.serve_forever()
    except KeyboardInterrupt:
        pass
    webServer.server_close()
