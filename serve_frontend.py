#!/usr/bin/env python3
"""
Simple HTTP server to serve the frontend.html file.
This is needed because browsers block localhost connections from file:// URLs.

Usage:
    python serve_frontend.py
    
Then open: http://localhost:8080/frontend.html
"""

import http.server
import socketserver
import os

PORT = 8080

class MyHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        # Add CORS headers to allow connections to localhost:8000 and localhost:6080
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        super().end_headers()

    def log_message(self, format, *args):
        # Custom log format
        print(f"[Frontend Server] {self.address_string()} - {format % args}")

if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    
    with socketserver.TCPServer(("", PORT), MyHTTPRequestHandler) as httpd:
        print("=" * 60)
        print("Frontend Server Started")
        print("=" * 60)
        print(f"Serving at: http://localhost:{PORT}")
        print(f"Open: http://localhost:{PORT}/frontend.html")
        print("=" * 60)
        print("Press Ctrl+C to stop")
        print()
        
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n\nShutting down server...")
            httpd.shutdown()
