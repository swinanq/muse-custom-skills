#!/usr/bin/env python3
"""Send a transactional email via Brevo (custom.brevo connector).

Usage:
  python3 brevo_send.py --to recipient@example.com --subject "Subject" --text "Body text"
  python3 brevo_send.py --to recipient@example.com --subject "Subject" --text-file /path/to/body.txt

The Brevo API key lives in the registered connection custom.brevo and is
never in this file. dynamic_credentials.py places a surrogate where Brevo
reads the key (api-key header); Muse swaps in the real credential only on
an approved request to api.brevo.com.

Sender is the verified Brevo sender: salefeet <chenwenjie19910121@gmail.com>.
"""
import argparse
import json
import sys
import urllib.request

sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request, read_json_response

SENDER_NAME = "salefeet"
SENDER_EMAIL = "chenwenjie19910121@gmail.com"
API_URL = "https://api.brevo.com/v3/smtp/email"


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused, verify the endpoint")


def main():
    ap = argparse.ArgumentParser(description="Send a Brevo transactional email")
    ap.add_argument("--to", required=True, help="Recipient email address")
    ap.add_argument("--subject", required=True, help="Email subject")
    ap.add_argument("--text", help="Plain-text body")
    ap.add_argument("--text-file", help="File containing the plain-text body")
    args = ap.parse_args()

    if args.text_file:
        with open(args.text_file, "r", encoding="utf-8") as f:
            text = f.read()
    elif args.text:
        text = args.text
    else:
        ap.error("provide --text or --text-file")

    payload = {
        "sender": {"name": SENDER_NAME, "email": SENDER_EMAIL},
        "to": [{"email": args.to}],
        "subject": args.subject,
        "textContent": text,
    }
    body = json.dumps(payload).encode("utf-8")
    request = urllib.request.Request(
        API_URL, data=body, method="POST",
        headers={"Content-Type": "application/json"},
    )
    add_surrogate_to_request(request, "custom.brevo", allowed_hosts=["api.brevo.com"])
    with urllib.request.build_opener(NoRedirect()).open(request, timeout=30) as response:
        print(json.dumps(read_json_response(response)))


if __name__ == "__main__":
    main()
