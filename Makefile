
run:
	uv run python3 pac-man.py config.json

lint:
	uv run flake8 --exclude .venv .
	uv run mypy . --warn-return-any \
	--warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs \
	--check-untyped-defs

clean:
	find . -type d -name  "__pycache__" -exec rm -r {} +
	find . -type d -name ".pytest_cache" -exec rm -r {} +
	find . -type d -name ".mypy_cache" -exec rm -r {} +

.SILENT: