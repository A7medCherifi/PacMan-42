
run:

	uv run python3 pac-man.py config.json


clean:
	find . -type d -name  "__pycache__" -exec rm -r {} +
	find . -type d -name ".pytest_cache" -exec rm -r {} +
	find . -type d -name ".mypy_cache" -exec rm -r {} +