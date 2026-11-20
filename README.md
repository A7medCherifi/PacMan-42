*This project has been created as part of the 42 curriculum by acherifi, abourach.*

# PacMan-42

## Description

PacMan-42 is a pac-man game written in Python with **pygame**. The player moves through a procedurally generated maze, eats pac-gums to score points and avoids four ghosts. Eating a super pac-gum makes the ghosts run away for a short time so they can be eaten for bonus points. The game has 10 levels with growing mazes and more gums, a time limit per level, 3 lives, a pause menu and a persistent highscore board.

The goal of the project is to build a complete, playable game around an existing maze generator package, with clean architecture, a validated configuration file.

## Instructions

**Requirements:** Python ≥ 3.10 and read toml file.

```bash
make run      # installs dependencies and runs: uv run python3 pac-man.py config.json
make lint     # type-checks the code with mypy
make clean    # removes cache directories
```

You can also run it with any config file: `uv run python3 pac-man.py <config.json>`.

**Controls**

| Key | Action |
|-----|--------|
| Arrow keys | Move |
| `P` | Pause / resume |
| `Esc` | Back / quit |
| `G` | Skip to next level (cheat) |
| `F` | Freeze ghosts (cheat) |
| `R` | Toggle ghost runaway mode (cheat) |
| `I` | Infinite lives (cheat) |

## Configuration

The game reads a JSON file passed as its only argument. Lines starting with `#` are treated as comments, unknown keys are ignored and duplicated keys are rejected. Every value is validated with **pydantic**: a missing key, a wrong type or a value out of range prints a warning and falls back to the default.

```json
{
    "points_per_pacgum": 10,
    "points_per_super_pacgum": 250,
    "points_per_ghost": 500,
    "seed": 42,
    "level_max_time": 60
}
```

| Key | Range | Default |
|-----|-------|---------|
| `points_per_pacgum` | 10 – 200 | 100 |
| `points_per_super_pacgum` | 200 – 500 | 250 |
| `points_per_ghost` | 500 – 800 | 500 |
| `seed` | 0 – 10000 | 42 |
| `level_max_time` (seconds) | 10 – 300 | 60 |

## Highscore

At the end of a game (win or lose) the player types a name (max 10 characters: letters, digits, spaces). The name and score are saved in `data/scores/scores.json` as a simple `{ "name": score }` object, and the **Scores** menu shows the top 10, sorted from highest to lowest.

- Only the **best score of each player** is kept, so a name appears once on the board.
- The file is validated on every load and save with a pydantic model: bad entries are dropped, and a broken or missing file is replaced instead of crashing the game.

We chose a plain JSON file because it is human-readable and (we like it), needs no extra dependency, and is enough for a local single-player game.

## Maze Generation

Mazes come from the provided **A-Maze-ing** package (`mazegenerator`, installed from the local wheel `mazegenerator-2.1.0-py3-none-any.whl`). `MazeCore` calls:

```python
MazeGenerator(size=(width, height), seed=seed).maze
```

which returns a 2D grid of integers where each value encodes the walls of a cell. `MazeUI` converts this grid into `Cell` objects (with open/closed walls and pixel coordinates) and draws them. Level 1 uses the configured `seed` (15×15) so it is reproducible; later levels use bigger mazes (17×17, then 17×19) with new layouts.

## Implementation

- **Game loop:** `GameEngine` runs the pygame loop at a fixed frame rate and switches between screens (menu, game, scores, popups) using enum states (`ScreenState`, `KeyState`, `HoverState`).
- **Movement:** Pac-Man and ghosts move cell by cell on the grid, with frame-by-frame interpolation between cells for smooth animation. Walls are checked through each `Cell`.
- **Ghost AI:** `PathFinder` uses **BFS** on the maze grid. Two ghosts chase Pac-Man with the shortest path, two follow random paths, and in runaway mode all ghosts take the path that maximises the distance to Pac-Man. Eaten ghosts respawn at their corner after a delay.
- **Levels:** each level regenerates the maze, places more gums, and resets the timer; the score carries over between levels.
- **Rendering:** all text, HUD and sprites are images from `assets/` (custom pixel font, animated sprites).
- **Validation:** pydantic for config and score files; custom `ParsingError` for fatal config errors.

## General Software Architecture

```
pac-man.py              entry point (pygame init + GameEngine)
mazegenerator/          A-Maze-ing package
src/
├── app.py              GameEngine: main loop, events, screen switching
├── game.py             Game: levels, lives, score, ties everything together
├── states.py           enums for screens, keys and hover states
├── errors.py           ParsingError
├── core/               game logic (no drawing)
│   ├── config/         Parsing + ValidConfig (pydantic)
│   ├── maze/           MazeCore, Cell, Gum
│   └── ghosts/         Ghost, GhostCore, PathFinder
└── ui/                 drawing and input
    ├── maze/           MazeUI  (extends MazeCore)
    ├── ghosts/         GhostUI (extends GhostCore)
    ├── player/         Player, PlayerImages
    ├── popups/         Popups, PausePOP
    ├── menu.py, buttons.py, dashboard.py, live_ui.py
```

The code separates **core logic** from **UI**: UI classes inherit from their core counterpart (`MazeUI → MazeCore → Cell`, `GhostUI → GhostCore → Ghost`) and only add rendering. `GameEngine` owns a `Game`, a `MainMenu`, a `Dashboard` and `Popups`; `Game` owns the `MazeUI`, `GhostUI`, `Player`, `Gum` and `GameStats` of the current level.

## Project Management

The work was split between the two team members: acherifi focused on the maze, ghosts, dashboard, config and popups, and abourach on the player, gums, HUD, main menu, and game. We worked on a shared Git repository with regular commits and merges, and tracked tasks and progress together. Planning documents are kept in the `project_management/` directory.

## Resources

- [pygame documentation](https://www.pygame.org/docs/)
- [pydantic documentation](https://docs.pydantic.dev/)
- [uv documentation](https://docs.astral.sh/uv/)
- [Breadth-first search – Wikipedia](https://en.wikipedia.org/wiki/Breadth-first_search)
- [The Pac-Man Dossier](https://www.gamedeveloper.com/design/the-pac-man-dossier) – ghost behaviour in maze-chase games
- [mypy documentation](https://mypy.readthedocs.io/)

### AI Usage

AI was used as an assistant for:
- helped with building this beautiful readme
- explaining pygame and debugging some specific errors
- reviewing docstrings and type hints
- helped in designing the assets of the game

All game logic, architecture and integration were designed and written by the team.
