from pathlib import Path


def asset(file_path: str) -> Path:
    """Get the path of a file inside the assets folder.

    Args:
        file_path: The path of the file inside of assets folder,

    Returns:
        The path to the asset file.

    Raises:
        FileNotFoundError: If the asset file does not exist.
    """
    project_root: Path = Path(__file__).resolve().parents[1]
    assets_dir: Path = project_root.joinpath("assets")
    path: Path = assets_dir.joinpath(file_path)

    if not path.exists():
        raise FileNotFoundError(f"Missing asset: {path}")
    return path
