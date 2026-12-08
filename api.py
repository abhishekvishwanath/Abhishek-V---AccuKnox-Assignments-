"""Simple REST API serving the data for PS1 Q1 (books) and PS1 Q2 (scores).

Run:  python api.py
Then: GET http://localhost:8000/books
      GET http://localhost:8000/scores
"""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer

BOOKS = [
    {"title": "Deep Learning", "author": "Ian Goodfellow", "year": 2016},
    {"title": "Pattern Recognition and Machine Learning", "author": "Christopher Bishop", "year": 2006},
    {"title": "Hands-On Machine Learning", "author": "Aurelien Geron", "year": 2017},
]

SCORES = [
    {"name": "Asha", "score": 88},
    {"name": "Rahul", "score": 72},
    {"name": "Meera", "score": 95},
    {"name": "Kiran", "score": 64},
    {"name": "Vikram", "score": 81},
]

ROUTES = {"/books": BOOKS, "/scores": SCORES}


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        data = ROUTES.get(self.path)
        status = 200 if data is not None else 404
        body = json.dumps(data if data is not None else {"error": "Not found"}).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    print("API running on http://localhost:8000 (GET /books, GET /scores)")
    HTTPServer(("localhost", 8000), Handler).serve_forever()
