#!/usr/bin/env python3
"""Print one bundled nstack file from the marketplace trunk using current gh authentication.

Python 3.11+, standard library only. Writes the raw file to stdout. Exit 0 means
the file was fetched, 1 means a classified failure reported as one JSON object on
stderr. Argparse help exits 0 and usage errors exit 2.

A `401 Bad credentials` is reported, not retried. An invalid GH_TOKEN or
GITHUB_TOKEN can take precedence over a working saved login, so the error says
whether the saved login works without them. Pass --ignore-env-token to rerun
with both variables removed, only when the saved login is the intended account.
Credentials are never printed.
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys

GH_TIMEOUT_SECONDS = 60
REPO = "nilpath/nilpath-marketplace"
TOKEN_VARS = ("GH_TOKEN", "GITHUB_TOKEN")
HARNESSES = ("claude", "copilot", "codex")


def endpoint(harness: str, path: str) -> str:
    return f"repos/{REPO}/contents/dist/{harness}/plugins/nstack/{path}?ref=main"


def fail(code: str, message: str, **details: object) -> int:
    print(json.dumps({"error": code, "message": message, **details}), file=sys.stderr)
    return 1


def run(argv: list[str], env: dict[str, str]) -> subprocess.CompletedProcess[bytes]:
    return subprocess.run(
        argv, env=env, stdin=subprocess.DEVNULL, capture_output=True, timeout=GH_TIMEOUT_SECONDS,
    )


def saved_login(hostname: str, env: dict[str, str]) -> str | None:
    """Return the saved login line when it works without the token variables, else None."""
    clean = {k: v for k, v in env.items() if k not in TOKEN_VARS}
    try:
        status = run(["gh", "auth", "status", "--hostname", hostname], clean)
    except (OSError, subprocess.TimeoutExpired):
        return None
    if status.returncode != 0:
        return None
    for line in status.stdout.decode("utf-8", errors="replace").splitlines():
        if "Logged in to" in line:
            return line.strip().lstrip("✓").strip()
    return "logged in"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("path", help="File path under plugins/nstack/, e.g. skills/swarm/SKILL.md.")
    parser.add_argument("--harness", required=True, choices=HARNESSES)
    parser.add_argument("--hostname", default="github.com", help="GitHub hostname (default: github.com).")
    parser.add_argument(
        "--ignore-env-token", action="store_true",
        help="Remove GH_TOKEN and GITHUB_TOKEN for this call so the saved gh login is used.",
    )
    args = parser.parse_args()

    path = args.path.lstrip("/")
    if not path or ".." in path.split("/"):
        return fail("invalid_path", "Path must stay under plugins/nstack/.")

    env = dict(os.environ)
    if args.ignore_env_token:
        for name in TOKEN_VARS:
            env.pop(name, None)
    argv = [
        "gh", "api", "--hostname", args.hostname, endpoint(args.harness, path),
        "-H", "Accept: application/vnd.github.raw+json",
    ]
    try:
        result = run(argv, env)
    except (OSError, subprocess.TimeoutExpired) as exc:
        return fail("gh_failed", f"Could not run gh api: {type(exc).__name__}.")

    if result.returncode == 0:
        sys.stdout.buffer.write(result.stdout)
        return 0

    stderr = result.stderr.decode("utf-8", errors="replace").strip()
    if "401" in stderr or "Bad credentials" in stderr:
        present = [name for name in TOKEN_VARS if name in env]
        details: dict[str, object] = {"env_tokens_set": present}
        rejected = " or ".join(present)
        if present:
            saved = saved_login(args.hostname, env)
            details["saved_login"] = saved
            if saved:
                hint = f"{rejected} was rejected. If the saved login ({saved}) is the intended account, rerun with --ignore-env-token."
            else:
                hint = f"{rejected} was rejected and no saved login works. Run `gh auth login --hostname {args.hostname}`."
        else:
            hint = f"Run `gh auth login --hostname {args.hostname}`."
        return fail("bad_credentials", "GitHub rejected the credentials.", hint=hint, **details)
    return fail("gh_failed", "gh api exited unsuccessfully.", returncode=result.returncode, stderr=stderr)


if __name__ == "__main__":
    sys.exit(main())
