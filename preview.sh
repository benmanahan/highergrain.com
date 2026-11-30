#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"
port="${1:-8000}"

if ! [[ "$port" =~ ^[0-9]+$ ]] || (( port < 1 || port > 65535 )); then
  echo "Usage: ./preview.sh [port]" >&2
  exit 1
fi

if ! command -v python3 >/dev/null 2>&1; then
  echo "Python 3 is needed to preview this site." >&2
  exit 1
fi

url="http://localhost:${port}/"
python3 -m http.server "$port" --bind 127.0.0.1 &
server_pid=$!
trap 'kill "$server_pid" 2>/dev/null || true' EXIT

ready=false
for (( attempt = 0; attempt < 30; attempt++ )); do
  if ! kill -0 "$server_pid" 2>/dev/null; then
    wait "$server_pid" || true
    echo "Could not start the preview server. Try another port: ./preview.sh 8001" >&2
    exit 1
  fi
  if python3 -c 'import sys, urllib.request; urllib.request.urlopen(sys.argv[1], timeout=1).close()' "$url" >/dev/null 2>&1; then
    ready=true
    break
  fi
  sleep 0.1
done

if [[ "$ready" != true ]]; then
  echo "Preview server did not become ready at $url" >&2
  exit 1
fi

echo "Higher Grain is running at $url"
echo "Press Ctrl+C to stop."

if [[ "${HG_PREVIEW_NO_OPEN:-}" != 1 ]]; then
  if command -v open >/dev/null 2>&1; then
    open "$url"
  elif command -v xdg-open >/dev/null 2>&1; then
    xdg-open "$url" >/dev/null 2>&1 || true
  fi
fi

wait "$server_pid"
