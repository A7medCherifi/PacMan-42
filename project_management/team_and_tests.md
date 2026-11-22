# Team organization, decisions and tests
 
Back to the [README.MD](README.md).
 
## 1. Team and roles
 
| Member | Main areas |
|---|---|
| abourach (`Abde-ssalam`) | Game engine, main menu, screen states, player movement and death animation, hearts, score and level timer, power panel, scores read from config |
| acherifi (`A7medCherifi`) | Maze and `Cell`, config parsing, ghosts and pathfinding, popups (pause, win, lose), dashboard, cheat keys, error handling, ghost speed and parser limits |
 
The areas above come from the git history: who committed which feature.
Shared work: merges into `main`, bug fixes, packaging and documentation.

 
## 2. How decisions were made
 
| Decision | Who | How |
|---|---|---|
| Folder structure (`core` and `ui`) | both | Agreed at the start of the engine work, kept the same for each new part |
| Respawn rule: Pac-Man in the middle, ghosts in the corners | both | Each side owns its reset: the player resets himself, the ghost method resets the ghosts |
| Cheat keys (G, R, F, I) | acherifi | Added to test levels, scared mode and freeze quickly |
| Config file instead of fixed values | both | Scores, time limit and seed can change without code |
| Pause design | both | One place shifts all timers when the game resumes |both | PyInstaller zip on itch.io, plus a README for players |
 
## 3. How issues were handled
 
1. Reproduce the bug and write down when it happens.
2. Add a print at the suspected line to confirm the cause.
3. Retest the same case, then one neighbor case.
4. Commit with a message that says what was fixed.
Work shared across the two code areas was agreed before editing, to avoid
conflicts.
 
## 4. Acceptance test plan
 
Result: P = pass, F = fail before fix and pass after.
 
### Menu and flow
 
| # | Feature | Test | Result |
|---|---|---|---|
| 1 | Start game | Click Start: the maze appears, level 1, 3 lives | P |
| 2 | Scores window | Open Scores, then Back: returns to the menu | P |
| 3 | Escape | Press ESC during the game: back to the menu, new game starts at level 1 | P |
| 4 | Pause | Press P: game and timers freeze, press P: they continue | F, fixed Nov 17 to 18 |
| 5 | Win and lose popups | Lose all lives or finish level 10: popup appears once, name saved, score in dashboard | F, fixed Nov 17 (infinite loop) |
 
### Gameplay
 
| # | Feature | Test | Result |
|---|---|---|---|
| 6 | Movement | Arrow keys move one cell at a time, walls block | P |
| 7 | Gums and score | Eating a gum adds the configured points, an empty cell adds nothing | F, fixed Nov 15 |
| 8 | Super gum | Ghosts get scared for 10 s, the POWER box counts down, all ghosts end together | F, fixed Nov 17 |
| 9 | Death | Touching a ghost: death animation at the death spot, then Pac-Man in the middle and ghosts in the corners | F, fixed Nov 10 |
| 10 | Lives | A heart is lost per death, 0 lives gives the lose popup | P |
| 11 | Level timer | Starts at the level start, resets on every level, frozen by pause | F, fixed Nov 16 to 18 |
| 12 | Levels | Eating all gums goes to the next level, 10 levels, bigger maze | P |
 
### Cheat keys
 
| # | Key | Test | Result |
|---|---|---|---|
| 13 | G | Skips to the next level | P |
| 14 | R | Scares and un-scares ghosts | P |
| 15 | F | Freezes and unfreezes ghosts | P |
| 16 | I | Infinite lives, infinity symbol shown | P |
 
### Packaging
 
| # | Test | Result |
|---|---|---|
| 17 | Unzip in an empty folder and run: menu appears, assets load | <fill> |
| 18 | Score is saved and shown in the dashboard after restart | <fill> |
| 19 | `config.json` is found, and a missing or invalid file gives a clear error | <fill> |
 
## 5. Bugs found and fixed
 
| Bug | Cause | Fix |
|---|---|---|
| Pac-Man could not move after respawn when he died mid-move | The movement progress counter was not reset | Reset it on respawn |
| Death animation played in the middle of the maze | The respawn happened at the moment of the hit | Respawn moved to the end of the animation |
| Score grew without eating gums | Every cell started with a gum, only 70 were drawn | Gums set only on chosen cells |
| Only one ghost chased Pac-Man when the power ended | The first ghost cleared the shared power state before the others | The end of the power is decided once for all ghosts |
| Timers kept running during pause | Each timer used the real clock | Start times are shifted by the pause length on resume |
| Power box showed 0.0 after a pause | The pause was counted as power time | Same fix as above |
| "YOU LOSE" printed forever | The engine ignored the result unless a cheat key was pressed | The result is handled on every frame |
| Old direction came back after respawn | The held key was read again | Pac-Man waits for a new key press after a respawn |
 