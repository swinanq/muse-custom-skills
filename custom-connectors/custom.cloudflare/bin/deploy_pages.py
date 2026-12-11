#!/usr/bin/env python3
"""Deploy a Cloudflare Pages project with wrangler using the stored credential.

Fetches a fresh hsurr: surrogate for custom.cloudflare, passes it to wrangler
as CLOUDFLARE_API_TOKEN (the egress proxy swaps it for the real token on
requests to api.cloudflare.com), creates the Pages project on first run,
then deploys the given directory.

Usage:
  deploy_pages.py --dir <site-dir> --project <name> --account <account_id>

The surrogate is not the real token. It is only placed in the child
process environment for the deploy run and is never printed or stored.
"""
import argparse
import os
import subprocess
import sys

sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import dynamic_credential_entry


def run(args, cwd, env):
    r = subprocess.run(args, cwd=cwd, env=env, capture_output=True, text=True, timeout=900)
    sys.stdout.write(r.stdout[-3000:])
    sys.stderr.write(r.stderr[-1500:])
    return r.returncode


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", required=True, help="site directory (has public/ and wrangler.toml)")
    ap.add_argument("--project", required=True, help="Pages project name")
    ap.add_argument("--account", required=True, help="Cloudflare account id")
    args = ap.parse_args()

    entry = dynamic_credential_entry("custom.cloudflare", "access_token")
    env = dict(os.environ)
    env["CLOUDFLARE_API_TOKEN"] = entry["surrogate"]
    env["CLOUDFLARE_ACCOUNT_ID"] = args.account

    rc = run(["npx", "wrangler", "pages", "project", "create", args.project,
              "--production-branch", "main"], args.dir, env)
    if rc != 0:
        # project may already exist; deploy anyway and let wrangler report
        print("project create exited non-zero; continuing to deploy")
    rc = run(["npx", "wrangler", "pages", "deploy", "public",
              "--project-name", args.project, "--commit-dirty=true"], args.dir, env)
    sys.exit(rc)


if __name__ == "__main__":
    main()
