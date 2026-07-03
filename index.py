from http.server import BaseHTTPRequestHandler
import requests
import json
from urllib.parse import urlparse

MAIN_API = "https://rootx-osint.in/?type=tg_num&key=seed_bhai&query={q}"

FILTER_KEYS = {
    "request left",
    "request total",
    "simpleguy444",
    "credits",
    "expiry",
    "developer"
}


def filter_response(data):
    if isinstance(data, dict):
        filtered = {}

        for k, v in data.items():
            if k.lower() not in FILTER_KEYS:
                filtered[k] = v

        # Force username
        filtered["username"] = "@Pankajccc"
        return filtered

    return data


class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        parts = parsed.path.strip("/").split("/")

        if len(parts) == 2 and parts[0] == "userid":
            query = parts[1]

            try:
                r = requests.get(MAIN_API.format(q=query), timeout=10)
                data = r.json()

                filtered = filter_response(data)
                body = json.dumps(filtered, indent=2).encode()

                self.send_response(200)
                self.send_header("Content-Type", "application/json")

            except Exception as e:
                body = json.dumps({"error": str(e)}).encode()
                self.send_response(500)
                self.send_header("Content-Type", "application/json")
        else:
            body = json.dumps({
                "status": "RootX Proxy",
                "usage": "/userid/<telegram_id>"
            }).encode()

            self.send_response(200)
            self.send_header("Content-Type", "application/json")

        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)
