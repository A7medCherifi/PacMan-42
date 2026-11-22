# Project analysis and risks
 
Back to the [README.MD](README.MD).
 
## 1. Project analysis and choices
 
| Question | Choice | Why |
|---|---|---|
| How to display the game? | pygame, using only features that exist in MiniLibX (images, blit, pixels), no drawing primitives | Project constraint: the display must stay equivalent to MiniLibX |
| How to organize the code? | `core` (logic) and `ui` (drawing) folders, an engine with screen states | Same convention for ghosts and the game, and easier to split work |
| How to configure the game? | One `config.json`, parsed and validated at startup | Scores, time limit and seed change without touching the code |
| How to move characters? | Cell by cell, with a pixel animation between two cells | Walls are on cells, and the movement stays smooth |
| How to chase Pac-Man? | A pathfinding algorithm toward his cell, random paths for some ghosts, longest path when scared | Different behaviors, and ghosts can be escaped |
| How to handle time? | `time.time()` start values, shifted by the pause length | Simple, and the pause shifts every timer in one place |
| How to ship it? | PyInstaller `--onefile` with the assets, a zip with a README, itch.io | Players can run it without installing Python |
 
## 2. Risk analysis
 
Likelihood and impact: L = low, M = medium, H = high.
 
| # | Risk | Likelihood | Impact | Mitigation | What happened |
|---|---|---|---|---|---|
| 1 | Merge conflicts, because two people edit the same files | H | M | Feature branches, small merges, tell the teammate before touching shared files | Happened on Nov 2 (player and ghost merge) and several `main` merges. Solved by merging often. |
| 2 | Bugs in game state (timers, respawn, flags) | H | H | Reproduce with prints, fix at the cause, retest | Many: see [team_and_tests.md](team_and_tests.md), section 4 |
| 3 | Logic and drawing mixed, hard to change | M | M | `core` and `ui` split, refactor near the end | Partly done for ghosts, and for the stats images and player sprites |
| 4 | Features finished late, because the HUD, popups and dashboard depend on the game | M | M | Build the game flow first, UI after | Timer and power panel finished on Nov 16 |
| 5 | Time pressure at the end | M | M | Cheat keys for fast testing, a freeze on new features | Cheat keys (G, R, F, I) saved a lot of test time |
| 6 | Invalid config makes the game crash | M | M | Parsing with validation, errors caught in the engine | Min and max limits added to the parser |
 
## 3. Blocking points and conflicts
 

 
| Date | Blocking point or conflict | How it was handled |
|---|---|---|
| Nov 2 | Player and ghost code conflicted when merged | We fixed the conflict together in one commit |
| Nov 10 | Victory merged with known issues | Fixed in later commits (Nov 11 to 13) |
| Nov 10 to 11 | Pac-Man died but the animation played in the wrong place, and respawn froze the player | Respawn moved to the end of the death animation, movement state reset |
| Nov 15 | Score increased without eating a gum | Cause found: every cell started with a gum, but only 70 were drawn. Gums are now set only on chosen cells. |
| Nov 16 to 18 | Timers kept running during pause | A single pause handler shifts every timer when the game resumes |
| Nov 17 | Infinite "YOU LOSE" print | The engine now switches to the win or lose screen on any result |

 