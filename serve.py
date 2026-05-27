#!/usr/bin/env python3
"""
Simple HTTP server to serve the frontend on port 3000
Run this alongside java PlacementServer (which runs on port 8080)
"""
import http.server
import socketserver
import os
import sys

PORT = 3001
FRONTEND_DIR = os.path.join(os.path.dirname(__file__), 'frontend')

class MyHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=FRONTEND_DIR, **kwargs)
    
    def log_message(self, format, *args):
        print(f"[{self.log_date_time_string()}] {format % args}")

try:
    with socketserver.TCPServer(("", PORT), MyHTTPRequestHandler) as httpd:
        print("╔════════════════════════════════════════╗")
        print("║   Frontend Server - STARTED            ║")
        print(f"║   http://localhost:{PORT}                      ║")
        print("║   (Make sure Java backend runs on 8080)║")
        print("║   Press Ctrl+C to stop                 ║")
        print("╚════════════════════════════════════════╝")
        httpd.serve_forever()
except KeyboardInterrupt:
    print("\n✓ Server stopped")
    sys.exit(0)
except OSError as e:
    if e.errno == 48 or e.errno == 98:
        print(f"✗ Error: Port {PORT} is already in use!")
        print(f"  Possible solution: Change PORT variable or kill process using port {PORT}")
    else:
        print(f"✗ Error: {e}")
    sys.exit(1)
