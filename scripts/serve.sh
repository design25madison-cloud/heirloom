#!/bin/sh
# Preview the site locally at http://localhost:8000 (or the port you pass).
# Usage: sh scripts/serve.sh [port]
# Check out the branch you want to see first, e.g. `git switch develop`.
set -eu
cd "$(dirname "$0")/.."
PORT="${1:-8000}"
echo "Serving $(git rev-parse --abbrev-ref HEAD 2>/dev/null || echo site) at http://localhost:$PORT  (Ctrl-C to stop)"
exec python3 -m http.server "$PORT" --bind 127.0.0.1
