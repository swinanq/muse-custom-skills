#!/usr/bin/env python3
"""Cloudflare API helper using the stored custom.cloudflare credential.

Usage:
  cf.py verify
  cf.py get /client/v4/accounts
  cf.py post /client/v4/accounts/<id>/storage/kv/namespaces '{"title":"ORDERS"}'
  cf.py get /client/v4/accounts/<id>/pages/projects

The credential is fetched as an hsurr: surrogate from authd and placed in
the Authorization header. The egress proxy swaps it for the real token.
Never prints the credential. Redirects are refused.
"""
import json
import sys
import urllib.request

sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request, read_json_response

API = "https://api.cloudflare.com"
ALLOWED = ["api.cloudflare.com"]
CRED = "custom.cloudflare"


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused, verify the endpoint")


def call(method, path, body=None):
    url = API + path
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method)
    if data is not None:
        req.add_header("Content-Type", "application/json")
    add_surrogate_to_request(req, CRED, allowed_hosts=ALLOWED)
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=60) as resp:
        return read_json_response(resp)


def main():
    if len(sys.argv) < 2:
        print("usage: cf.py <verify|get|post|put|delete> [path] [json-body]", file=sys.stderr)
        sys.exit(2)
    cmd = sys.argv[1]
    try:
        if cmd == "verify":
            out = call("GET", "/client/v4/user/tokens/verify")
        elif cmd in ("get", "post", "put", "delete"):
            path = sys.argv[2]
            body = json.loads(sys.argv[3]) if len(sys.argv) > 3 else None
            out = call(cmd.upper(), path, body)
        else:
            print(f"unknown command: {cmd}", file=sys.stderr)
            sys.exit(2)
    except urllib.error.HTTPError as e:
        print(json.dumps({"http_error": e.code, "body": e.read().decode(errors="replace")[:500]}))
        sys.exit(1)
    print(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
