#!/usr/bin/env bash
# spawn.sh <model: opus|sonnet|haiku|fable> <name> <prompt-file> <usd-cap>
# Launches one detached claude -p agent as a systemd user unit and returns at once.
# Result JSON: $W/logs/<name>.json (empty until the agent exits). Wait with: wait.sh <name>
# Hard limits: 45 spawns besides the lead, summed caps (lead excluded) <= $150.
# Per-model cap limits: opus <= 10, sonnet <= 4, haiku <= 1.
set -euo pipefail
W="${AI_STACK_DIR:-$(cd "$(dirname "$0")/.." && pwd)}"
CLAUDE="${CLAUDE_BIN:-claude}"
model="$1"; name="$2"; prompt="$3"; cap="$4"
case "$model" in
  opus) mid=claude-opus-5-5; max=10;; sonnet) mid=claude-sonnet-5-5; max=4;; haiku) mid=claude-haiku-5-5; max=1;;
  fable) [ "$name" = lead ] || { echo "fable is for the lead only" >&2; exit 2; }; mid=claude-fable-5-2; max=25;;
  *) echo "model must be opus|sonnet|haiku" >&2; exit 2;;
esac
[[ "$name" =~ ^[a-z0-9-]+$ ]] || { echo "name: lowercase letters, digits, dashes only" >&2; exit 2; }
case "$prompt" in /*) ;; *) prompt="$W/$prompt";; esac
[ -f "$prompt" ] || { echo "no prompt file $prompt" >&2; exit 2; }
[ -e "$W/logs/$name.json" ] && { echo "name $name already used" >&2; exit 2; }
[[ "$cap" =~ ^[0-9]+(\.[0-9]+)?$ ]] || { echo "cap must be a number" >&2; exit 2; }
awk -v c="$cap" -v m="$max" 'BEGIN{exit (c>m)?0:1}' && { echo "cap for $model is at most \$$max" >&2; exit 2; }
if [ "$name" != lead ]; then
  count=$(awk -F'\t' '$3!="lead"' "$W/logs/spawn.log" 2>/dev/null | grep -c . || true)
  [ "${count:-0}" -ge 45 ] && { echo "agent limit (45) reached" >&2; exit 3; }
  summed=$(awk -F'\t' '$3!="lead"{gsub(/\$/,"",$4); s+=$4} END{print s+0}' "$W/logs/spawn.log" 2>/dev/null || echo 0)
  over=$(awk -v s="$summed" -v c="$cap" 'BEGIN{print (s+c>150)?1:0}')
  [ "$over" = 1 ] && { echo "summed caps would pass \$150 (now \$$summed)" >&2; exit 3; }
fi
web="WebSearch,WebFetch,Bash(curl:*)"
case "$model" in
  fable|opus) tools="Read,Grep,Glob,Write,Edit,$web,Bash($W/spawn.sh:*),Bash($W/wait.sh:*),Bash(python3:*),Bash(ls:*)";;
  sonnet) tools="Read,Grep,Glob,Write,Edit,$web,Bash(python3:*),Bash(ls:*)";;
  haiku) tools="Read,Grep,Glob,Write,Edit,$web,Bash(python3:*),Bash(ls:*)";;
esac
cat "$W/context/rules.md" "$prompt" > "$W/logs/$name.prompt.md"
printf '%s\t%s\t%s\t$%s\t%s\n' "$(date -Is)" "$model" "$name" "$cap" "$prompt" >> "$W/logs/spawn.log"
: > "$W/logs/$name.json"
systemd-run --user -q --unit="aistack-$name" -E PATH="/usr/local/bin:/usr/bin:/bin" -E HOME="$HOME" \
  -E BASH_DEFAULT_TIMEOUT_MS=600000 -E BASH_MAX_TIMEOUT_MS=600000 --working-directory="$W" \
  -p MemoryMax=3G -p MemorySwapMax=0 -p OOMPolicy=continue \
  bash -c "nice -n 10 env -u ANTHROPIC_PROFILE -u ANTHROPIC_API_KEY -u ANTHROPIC_AUTH_TOKEN $CLAUDE -p --model $mid --max-budget-usd $cap --max-turns 400 \
    --allowedTools '$tools' --output-format json < '$W/logs/$name.prompt.md' > '$W/logs/$name.json.tmp' 2> '$W/logs/$name.err'; mv '$W/logs/$name.json.tmp' '$W/logs/$name.json'"
echo "launched $name ($model, cap \$$cap). Result: $W/logs/$name.json. Wait with: $W/wait.sh $name"
