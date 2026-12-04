# factory-pilot

Throwaway pilot for the homelab's SuperPlane factory. An agent opens PRs here; the
`main` ruleset (PR required, `test` check from GitHub Actions only, no force-push,
no deletion, no bypass) decides what merges.

CI's `test` job refuses PRs that change existing tests, pytest config, `conftest.py`
or the CI requirements; those need a human. Run the tests locally with
`uv run --no-project --with pytest==9.2.0 pytest`.
