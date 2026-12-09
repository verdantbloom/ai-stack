#!/usr/bin/env bash
# wait.sh <name> [<name> ...]  Waits up to 9 minutes for the named agents; prints each one's state.
W="${AI_STACK_DIR:-$(cd "$(dirname "$0")/.." && pwd)}"
for i in $(seq 1 54); do
  pending=0
  for n in "$@"; do [ -s "$W/logs/$n.json" ] || pending=1; done
  [ $pending -eq 0 ] && break
  sleep 10
done
for n in "$@"; do
  if [ -s "$W/logs/$n.json" ]; then
    echo "$n: DONE $(jq -r '"error=\(.is_error) cost=$\(.total_cost_usd) turns=\(.num_turns)"' "$W/logs/$n.json" 2>/dev/null) report=$W/reports/$n.md"
  else
    echo "$n: still running (call wait.sh again)"
  fi
done
