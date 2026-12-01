.DEFAULT_GOAL := help

.PHONY: help setup lint fix token clean

help: ## List every target
	@awk -F':.*##' '/^[a-zA-Z0-9_%-]+:.*##/ {printf "  make %-7s %s\n", $$1, $$2}' $(MAKEFILE_LIST)

setup: ## Create the environment from the lock and arm the commit hook
	uv sync
	git config core.hooksPath .githooks

lint: ## Check style and formatting; the commit hook runs this
	uv run ruff check .
	uv run ruff format --check .

fix: ## Fix lint findings and reformat
	uv run ruff check --fix .
	uv run ruff format .

token: ## Cache the aocd session token from the dotfiles .env
	bash scripts/aoc-token.sh

clean: ## Remove the virtual environment and bytecode caches
	rm -rf .venv 2026/__pycache__ __pycache__

day%: ## Run one day's solution in the latest year, e.g. make day01
	@year="$$(ls -d 20?? | sort | tail -1)"; \
	uv run "$$year/day$*.py"
