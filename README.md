# Advent of Code

This repository holds solutions for https://adventofcode.com, one directory per year.

## Setup

1. Run `make setup` to create the environment from `uv.lock` and enable the commit hook.
2. Run `make token` to copy `AOC_SESSION` from `~/workspace/dotfiles/.env` to `~/.config/aocd/token`. Run it again after you rotate the token.
3. Run `uv add <package>` to add a dependency.
4. Run `make help` to list all targets.

Setup details are in `agents/aoc-2026/research.md`.

## Daily loop

1. Read the puzzle at https://adventofcode.com/2026/day/N.
2. Write your solution in `2026/dayNN.py`.
3. Run `make dayNN` to print your answers.
4. Submit your answers on the site, or call `aocd.submit(answer, part="a")`.

## Rules

- Do not commit puzzle text or inputs.
- Do not commit the session token.
- Do not send automated requests outside `aocd`.
- Have fun!
