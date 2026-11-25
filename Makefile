CONFIG=config.json

.PHONY: install run debug lint clean

install:
	uv sync

run:
	uv run python3 pac-man.py $(CONFIG)

debug:
	uv run python3 -m pdb pac-man.py $(CONFIG)

lint:
	uv run flake8 pac-man.py src/
	uv run mypy pac-man.py src/ --warn-return-any \
	--warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs \
	--check-untyped-defs

deploy:
	uv run  pyinstaller --onefile --name ba9-man --add-data "assets:assets" pac-man.py

clean:
	rm -rf .mypy_cache .pytest_cache
	find . -name "__pycache__" -exec rm -rf {} +

.SILENT: