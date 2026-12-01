#!/usr/bin/env bash
# The dotfiles .env is the master store for AOC_SESSION but shells never
# source it, so aocd reads the token from its config file instead.
set -euo pipefail

ENV_FILE="${DOTFILES:-$HOME/workspace/dotfiles}/.env"
TOKEN_FILE="${XDG_CONFIG_HOME:-$HOME/.config}/aocd/token"

value="$(sed -n 's/^AOC_SESSION=//p' "$ENV_FILE" | head -n 1)"
[ -n "$value" ] || { printf 'AOC_SESSION missing from %s\n' "$ENV_FILE" >&2; exit 1; }

mkdir -p "$(dirname "$TOKEN_FILE")"
umask 077
printf '%s\n' "$value" > "$TOKEN_FILE"
printf 'Cached aocd token in %s\n' "$TOKEN_FILE"
