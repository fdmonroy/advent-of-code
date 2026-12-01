# Advent of Code

This repository holds solutions for https://adventofcode.com, one directory per year. The 2026 event runs 12 days, from December 1 to December 12, with 24 stars in total. Each day has 2 puzzles, and each puzzle gives 1 star. Each puzzle unlocks at midnight EST, 05:00 UTC.

## Setup

1. Run `make setup`. The command creates the environment from `uv.lock` and activates the hook that runs `make lint` on every commit.
2. Run `make token`. The command runs `scripts/aoc-token.sh`, which reads `AOC_SESSION` from `~/workspace/dotfiles/.env` and writes the token to `~/.config/aocd/token`. The session token is the credential in your browser cookie for https://adventofcode.com. Shells do not load the dotfiles `.env`, so the token must reach `aocd` through this file. After you rotate the session token, run `make token` again.
3. When you need a new dependency, run `uv add <package>`. `uv run` syncs the environment automatically before each run.
4. Run `make help` for a list of all targets.

## Daily loop

1. Read the puzzle at https://adventofcode.com/2026/day/N.
2. Solve the puzzle in `2026/dayNN.py`. `aocd` fetches your input once and serves it from its cache under `~/.config/aocd`.
3. Run `make dayNN` to print your answers.
4. Submit your answers on the site. As an alternative, call `aocd.submit(answer, part="a")`. `aocd` refuses duplicate answers and answers it rejected before.

## Rules

- Do not include puzzle text or inputs in this repository. The Advent of Code about page asks repositories not to include them, and inputs differ by user.
- Never commit the session token. It is a credential.
- Do not send automated requests beyond `aocd`. It fetches each input once and caches it.

## Research

`agents/aoc-2026/research.md` holds the research behind this setup. Each claim in it cites its source.
