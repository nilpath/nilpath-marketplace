# Fetch a bundled file from trunk

[Script](../scripts/fetch_nstack_trunk.py). Prints one bundled nstack file from the
marketplace `main` branch. Requires Python 3.11+ and an authenticated `gh`.

## Run

```bash
python3 "${CLAUDE_PLUGIN_ROOT}/skills/nstack-flow/scripts/fetch_nstack_trunk.py" --harness claude <path under plugins/nstack>
```

The path is relative to `plugins/nstack/`, such as `skills/swarm/SKILL.md`. The
file goes to stdout. On failure, the script exits 1 and prints one JSON object to
stderr. If a read fails, stop. Do not substitute another ref or a local copy.

## Fix bad credentials

An invalid `GH_TOKEN` or `GITHUB_TOKEN` can take precedence over a working saved
`gh` login. After a `401`, the script reports `bad_credentials`, the names of the
variables that are set (never their values), and `saved_login`, the result of
checking the saved login without them.

If `saved_login` is the account you intend to use, rerun with
`--ignore-env-token`. That option removes both variables for that one call. Do
not guess which tool set them.
