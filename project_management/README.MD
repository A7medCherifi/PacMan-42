# Project management
 
Pac-Man (42 project), built by abourach and acherifi o with Python and pygame.
 

 
| Document | What it contains |
|---|---|
| **README.md** (this file) | Approach, tools, timeline, actual progress |
| [RISKS.MD](RISKS.MD) | Project analysis, risk analysis, blocking points and conflicts |
| [team_and_tests.md](team_and_tests.md) | Team organization, decisions, acceptance test plan, bugs found and fixed |
 
## 1. Approach
 
- **Method:** small iterations, one feature at a time, from a first playable
  skeleton (menu, maze) to the full game (ghosts, lives, popups, dashboard).
- **Work split:** by feature, with one person owning each area (see
  [team_and_tests.md](team_and_tests.md)).
- **Tools:**
  - Git and GitHub: one branch per feature (`feature/ux`, `feature/ghosts`,
    `feature/victory`, `score_ui`), merged into `main` with pull requests
    (#22, #27, #32) and direct merges.
  - Commit messages as a progress log (the full history is in `git log`).
  - `uv` for dependencies (`pyproject.toml`, `uv.lock`), PyInstaller for
    packaging, itch.io for distribution.


 
## 2. Actual progress
 
| Period | What was delivered | Main branches |
|---|---|---|
| Oct 22 to 24 | Project setup (`pyproject.toml`, `uv.lock`), game engine, main menu, screen states, maze window | `main` |
| Oct 24 to 28 | Config parsing, `Cell` object, first Pac-Man move, first ghosts | `main` |
| Oct 31 to Nov 2 | Ghost animation and directions, pathfinding to the center, player movement, ghosts track Pac-Man | `main` |
| Nov 3 to 7 | Larger mazes on early levels, level skip cheat, pause popup, freeze and run-away cheats | `feature/ux` (PR #22) |
| Nov 9 to 10 | Lose and victory popups, player death animation, username saved to json | `feature/ux`, `feature/victory` |
| Nov 11 to 13 | Dashboard and scores window, scores read from `config.json`, hearts, seed for level 1 | `feature/ghosts` (PR #27), `feature/ux` (PR #32) |
| Nov 14 to 16 | Level timer, score UI, power panel, hearts fix on level change, ghost speed and config limits | `score_ui`, `main` |
| Nov 17 to 22 | Pause that freezes all timers, power countdown, bug fixes, refactor, docstrings, packaging, README | `main` |
 
