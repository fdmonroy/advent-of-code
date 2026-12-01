# Advent of Code

Solutions for https://adventofcode.com, one directory per year. The 2026 event runs 12 days (December 1 to December 12), 2 stars per day, 24 stars total, unlocking each day at midnight EST, 05:00 UTC.

## Setup

1. `make setup` creates the environment from `uv.lock` and arms the ruff hook on commit.
2. `make token` caches the session token: `scripts/aoc-token.sh` reads `AOC_SESSION` from `~/workspace/dotfiles/.env` into `~/.config/aocd/token`, where `aocd` looks it up. Shells never source the dotfiles `.env`, so the token file is the delivery path. Rerun it after rotating the session token.
3. `uv add <package>` installs new dependencies; `uv run` syncs the environment automatically before running.
4. `make help` lists every target.

## Daily loop

1. Read the puzzle at https://adventofcode.com/2026/day/N.
2. Solve in `2026/dayNN.py`. The input arrives through `aocd`, fetched once and then served from its cache under `~/.config/aocd`.
3. Run with `make dayNN`.
4. Submit on the site, or call `aocd.submit(answer, part="a")`, which refuses duplicate and already rejected answers.

## Rules

- No puzzle text and no inputs in this repo; the AoC about page asks repositories not to include them, and inputs are personalized per user anyway.
- The session token is a credential; it never enters this repo.
- No automated traffic beyond aocd fetching each input once.

## Research

`agents/aoc-2026/research.md` holds the sourced research behind this setup.
