# 👻 Haunted Mansion
live demo : https://manhal-shehla-game-ai-pbl.streamlit.app/#tests

**An AI-assisted puzzle and escape game powered by BFS, DFS, Greedy Best-First Search and A\***

![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)
![Pygame](https://img.shields.io/badge/Desktop-Pygame-2E8B57)
![Streamlit](https://img.shields.io/badge/Browser-Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![Tests](https://img.shields.io/badge/tests-73%20passing-brightgreen?logo=pytest&logoColor=white)
![Course](https://img.shields.io/badge/Course-Artificial%20Intelligence-4B3FA8)

Haunted Mansion is a puzzle and escape game written in Python. The player is an explorer trapped in a haunted mansion who must clear four puzzle rooms to escape. Behind the game sit four classical search algorithms, written from scratch, that give hints, solve rooms on request, drive the enemy ghost and are compared against one another on identical puzzles.

It was built as a Project-Based Learning (PBL) assignment for **Artificial Intelligence (Third Semester)** at the **National University of Technology (NUTECH), Islamabad**.

![Main menu of the desktop game](docs/images/main-menu.png)

---

## Table of contents

- [Highlights](#highlights)
- [Screenshots](#screenshots)
- [The game](#the-game)
  - [Story](#story)
  - [The four rooms](#the-four-rooms)
  - [Rules](#rules)
  - [Controls](#controls)
- [Difficulty levels](#difficulty-levels)
- [The AI](#the-ai)
  - [Search problem formulation](#search-problem-formulation)
  - [The four algorithms](#the-four-algorithms)
  - [Heuristics](#heuristics)
  - [How the AI is used in the game](#how-the-ai-is-used-in-the-game)
- [Getting started](#getting-started)
- [Project structure](#project-structure)
- [Level generation](#level-generation)
- [Benchmark results](#benchmark-results)
- [Testing](#testing)
- [Issues found and improvements](#issues-found-and-improvements)
- [Future work](#future-work)
- [Team](#team)
- [Acknowledgements](#acknowledgements)

---

## Highlights

- **Four rooms, three difficulty levels.** A maze, a locked room, a sliding-tile puzzle and a rune-collecting maze, each on Easy, Medium and Hard.
- **Four search algorithms from scratch.** Breadth-First Search, Depth-First Search, Greedy Best-First Search and A\*, all returning the same result record so they can be compared directly.
- **The AI is visible.** Ask for progressive hints, watch an algorithm solve a room step by step with a live "brain panel", or run all four on the same puzzle and compare them on a dashboard.
- **An enemy that learns with the level.** The ghost wanders randomly on Easy, uses Greedy search on Medium and A\* on Hard.
- **Desktop and browser versions.** A Pygame desktop game and a Streamlit-deployed browser version that share the same puzzles and search code.
- **Measured, not assumed.** A benchmark on 20 random puzzles per room and level confirms that A\* matches BFS in path length while exploring far fewer states.
- **73 automated tests** plus scenario-based end-to-end runs.

---

## Screenshots

| | |
|---|---|
| ![Difficulty selection](docs/images/difficulty-select.png) **Difficulty selection** with three levels | ![Mansion map](docs/images/mansion-map.png) **Mansion map** with the four rooms (Medium level) |
| ![Locked Room](docs/images/room2-locked-room.png) **Room 2, Locked Room:** the key must be collected first | ![Ancient Seal](docs/images/room4-ancient-seal.png) **Room 4, Ancient Seal:** three runes must be collected |
| ![AI Solve and Compare dashboard](docs/images/ai-compare-dashboard.png) **AI Solve and Compare dashboard** on the Forgotten Tiles room | ![A* with the AI brain panel](docs/images/astar-brain-panel.png) **A\* solving** the Forgotten Tiles room with the AI brain panel |
| ![Escape screen](docs/images/escape-screen.png) **Escape screen** after clearing all four rooms | |

---

## The game

### Story

The explorer enters a haunted mansion whose doors close behind them. A friendly ghost called **Wisp** guides the player, while a **red ghost** patrols the rooms. To escape, the player must clear four rooms in order. The game is won by clearing all four rooms on a difficulty level and lost when all lives in a room are used up.

### The four rooms

| # | Room | Goal |
|---|------|------|
| 1 | **Maze Chamber** | Find the way to the exit door (bottom-right corner) through a randomly generated maze. |
| 2 | **Locked Room** | Collect the key first, then reach the exit. The exit only counts while holding the key. |
| 3 | **Forgotten Tiles** | Slide the tiles into order, 1 to 8, with the blank last (the classic 8-puzzle). |
| 4 | **Ancient Seal** | Collect all three runes, then reach the exit. |

![Easy level: Maze Chamber](docs/images/level-easy.png)

### Rules

- **Rooms in order.** Room 2 opens only after Room 1 is cleared, and so on. Clearing the last room wins the level.
- **Lives.** The player has 3 lives in every room. A life is lost when the ghost catches the explorer, the time runs out or the move limit is reached. The room then restarts on the same puzzle.
- **Move limit and timer.** Each room has a limited number of moves and a countdown timer, both of which become stricter on higher levels.
- **Hints.** A limited number of hints is available per room (3, 2 or 1 depending on the level).
- **Three ways to play.** Solve it yourself, ask the AI for hints, or let the AI solve the room and compare all four algorithms.
- **Level progression.** Medium unlocks after Easy is cleared, and Hard after Medium. Every new launch of the game starts again at Easy.

### Controls

| Key / action | Effect |
|--------------|--------|
| Arrow keys or `WASD` | Move the explorer, or slide a tile in the Forgotten Tiles room |
| `H` | Ask the chosen algorithm for a hint |
| `C` | Run all four algorithms on the current puzzle and open the comparison dashboard |
| `S`, or keys `1` to `4` | Solve the room with the chosen algorithm, or with BFS / DFS / Greedy / A\* |
| `R` | Restart the same puzzle |
| `Space`, `F` | While an algorithm is being watched: pause, fast forward |
| `Enter` | Continue to the next room once the AI has solved the current one |
| `Esc` | Back to the menu / map |
| `F1` | Unlock all levels (for demonstration) |

---

## Difficulty levels

The levels are not just labels. Every row below is a separate setting in `data/difficulty_settings.py`.

| Setting | Easy | Medium | Hard |
|---------|------|--------|------|
| Maze size (cells) | 9 × 9 | 13 × 13 | 17 × 17 |
| Extra openings (loops) | 8 | 18 | 34 |
| Tile puzzle scramble moves | 10 | 22 | 34 |
| Ghost brain (AI) | Random | Greedy | A\* |
| Ghost steps every | 2 player moves | 3 player moves | 2 player moves |
| Ghost acts if player idle for | 2.5 s | 1.7 s | 1.0 s |
| Move limit factor | 2.2 × optimal | 1.6 × optimal | 1.4 × optimal |
| Time per room | 150 s | 120 s | 100 s |
| Hints per room | 3 | 2 | 1 |
| Lives per room | 3 | 3 | 3 |

**Easy** is beginner friendly: a small maze, a ghost that moves at random, a generous move limit and three hints. **Medium** uses a larger maze and a ghost that heads straight for the player with Greedy search, with a tighter limit and fewer hints. **Hard** has the largest mazes, a ghost that takes the shortest path with A\*, the strictest move limit and time, and a single hint.

| Medium | Hard |
|--------|------|
| ![Medium level](docs/images/level-medium.png) | ![Hard level](docs/images/level-hard.png) |

---

## The AI

The project uses heuristic and uninformed **state-space search**. BFS and DFS are *uninformed*: they know nothing about the goal except how to recognise it. Greedy Best-First Search and A\* are *informed*: they use a heuristic `h(n)` to decide which state to expand next.

All four algorithms live in the `ai_engine` package and return the same result record (path, number of moves, list of explored states, running time). A shared safety limit of **200,000 explored states** stops any search that would run too long.

### Search problem formulation

Each room is modelled as a search problem with the same interface: a start state, a function that returns neighbouring states, a goal test and a heuristic estimate of the remaining distance. Because all rooms share this interface, the same four algorithms solve every room without any change.

| Room | State | Goal | Actions and heuristic `h(n)` |
|------|-------|------|------------------------------|
| 1. Maze Chamber | `(row, col)` | Exit door, bottom-right corner | Move up, down, left or right through an open cell. `h` = Manhattan distance to the exit. |
| 2. Locked Room | `(row, col, has_key)` | Exit, but only while holding the key | Same moves; stepping on the key cell sets `has_key`. `h` = distance to key + key to exit, or distance to exit once the key is held. |
| 3. Forgotten Tiles | Tuple of 9 numbers (`0` = blank) | Tiles in order 1 to 8, blank last | Slide the blank up, down, left or right (8-puzzle). `h` = sum of the Manhattan distances of all tiles from their goal squares. |
| 4. Ancient Seal | `(row, col, runes)` with runes as a 3-bit mask | Exit with all three runes (`mask = 7`) | Same moves; stepping on a rune sets its bit. `h` = largest rune-then-exit trip among the runes still missing. |

The Locked Room and the Ancient Seal show why a state must contain more than the position. Standing on the exit cell is not the same state as standing on it with the key, so the key and the collected runes are part of the state itself.

### The four algorithms

| Algorithm | Type | Frontier | Strength in this game | Weakness in this game |
|-----------|------|----------|-----------------------|-----------------------|
| **BFS** | Uninformed | Queue (FIFO) | Always finds the shortest solution; used to measure the optimal move limit of each room. | Explores very many states in the tile puzzle. |
| **DFS** | Uninformed | Stack (LIFO) | Uses little memory; explores few states in mazes. | Very long paths, especially in the tile puzzle. |
| **Greedy** | Informed | Priority queue by `h(n)` | Fastest and explores the fewest states in the grid rooms; cheap enough to drive the Medium ghost every step. | Paths can be longer than necessary. |
| **A\*** | Informed | Priority queue by `f(n) = g(n) + h(n)` | Shortest path with far fewer explored states than BFS; used for hints and the Hard ghost. | Slightly more work per state (priority queue and cost tracking). |

A\* is the **default algorithm** of the game. A simplified version of its core loop:

```python
heap = [(h(start), 0, start)]; g = {start: 0}; closed = set()

while heap:
    state = heappop(heap)[2]              # smallest g + h
    if state in closed: continue
    closed.add(state)
    if puzzle.is_goal(state): return rebuild_path(parent, state)
    for nxt in puzzle.neighbors(state):
        cost = g[state] + 1
        if nxt not in closed and cost < g.get(nxt, inf):
            g[nxt] = cost; parent[nxt] = state
            heappush(heap, (cost + h(nxt), count, nxt))
```

### Heuristics

All heuristics are **admissible**: they never overestimate the number of moves still required.

- The Manhattan distance cannot be larger than the true path length in a grid.
- The sum of the tile distances is a lower bound for the 8-puzzle, because every move shifts only one tile by one square.
- In the Locked Room the player must first reach the key and then the exit, and in the Ancient Seal every missing rune must be visited before the exit, so the largest of those trips is a lower bound as well.

An admissible heuristic is what allows A\* to return optimal paths, which the automated tests confirm.

### How the AI is used in the game

| Feature | What it does |
|---------|--------------|
| **Hints** | The chosen algorithm searches from the explorer's current position. Hint 1 gives a direction, hint 2 marks the next move, hint 3 shows the next five moves. |
| **AI Solve** | The chosen algorithm computes a full solution which is played move by move on the board. The ghost, clock and move limit pause. A *brain panel* shows states expanded, the current state, `h(n)` and the path length. |
| **Compare mode** | All four algorithms run on the identical puzzle state. A dashboard shows moves, states explored and time with bar charts and a short explanation. Each algorithm can then be watched step by step. |
| **Enemy ghost** | Random on Easy, Greedy on Medium, A\* on Hard, so the AI opponent becomes visibly smarter with the level. |

![AI Solve and Compare dashboard](docs/images/ai-compare-dashboard.png)

---

## Getting started

### Requirements

- Python 3
- `pip`

### Install and run the desktop game

```bash
git clone https://github.com/ManhalCodes-byte/haunted-mansion.git
cd haunted-mansion

python -m pip install -r requirements-desktop.txt

python main.py
```

### Run the tests

```bash
python -m pytest -v
```

### Reproduce the benchmark

```bash
python -m analytics.benchmark
```

### Run the browser version locally

```bash
python -m streamlit run streamlit_app.py
```

If Streamlit is not installed yet, install it first with `python -m pip install streamlit`.

The browser version is also deployed on **Streamlit Community Cloud** from this repository. Besides the playable game it contains the team page, an algorithm laboratory, the benchmark, a live test run and a checklist of the project requirements.

---

## Project structure

```
haunted-mansion/
├── main.py                     # Starts the desktop game
├── ai_engine/                  # The four search algorithms
│   ├── bfs.py
│   ├── dfs.py
│   ├── greedy.py
│   ├── astar.py
│   ├── search_problem.py       # Shared result format and path rebuilding
│   └── search_runner.py        # Runs one algorithm, or all four on the same state
├── puzzles/                    # The four rooms as search problems
│   ├── maze_puzzle.py
│   ├── locked_room.py
│   ├── sliding_tiles.py
│   ├── final_challenge.py
│   └── puzzle_generator.py     # Random maze generation
├── mansion/
│   └── ghost.py                # Enemy ghost: Random, Greedy or A* brain
├── core/
│   ├── level_manager.py        # Room class: rules, move limit, lives, time, hints, AI solving
│   └── progress.py             # Statistics
├── data/
│   └── difficulty_settings.py  # All settings of the three levels
├── interface/                  # Pygame screens, buttons, dashboard, brain panel, drawing code
├── analytics/
│   └── benchmark.py            # Runs all algorithms on many random puzzles
├── tests/
│   └── test_game.py            # 73 automated pytest tests
├── streamlit_app.py            # Project page and browser version
├── web_game.html               # Playable browser game
└── web_data.py                 # Levels and search results for the browser game
```

### Key classes and functions

- **`Room`** (`core/level_manager.py`) holds one room: the puzzle, the explorer's state, ghost, lives, hints, time and move budget. `player_move()` applies a move, lets the ghost act and checks the catch, the move limit and the goal. `lose_life()` resets the room. `start_ai_solve()` and `ai_step()` play an AI solution, and `hint()` gives the progressive hints.
- **`search(puzzle, start, name)` and `compare()`** (`ai_engine/search_runner.py`). `search()` runs one algorithm by name. `compare()` runs all four from the same state and averages the running time over three runs.
- **`next_step()`** (`mansion/ghost.py`) returns the ghost's next cell: a random open neighbour, or the second cell of the path found by Greedy or A\* towards the player.
- **`make_grid()`** (`puzzles/puzzle_generator.py`) carves a connected maze and then opens extra walls.
- **`benchmark.collect()`** (`analytics/benchmark.py`) gives identical random puzzles to all four algorithms and records moves, states explored and time.

---

## Level generation

- **Mazes.** Rooms 1, 2 and 4 use a randomly generated grid. A depth-first carving procedure first creates a maze that is always connected. A number of additional walls is then removed to create loops, so that several routes exist and the algorithms really differ in the path they find.
- **Sliding tiles.** The board is scrambled by applying a number of legal moves to the solved board, which guarantees that the puzzle is solvable. A larger scramble gives a harder puzzle.
- **Move limit.** For every new room BFS first computes the shortest solution length. The move limit is that length multiplied by a level factor (2.2, 1.6 or 1.4), rounded up, plus 2 spare moves. The limit is therefore always fair but gets tighter on harder levels.

---

## Benchmark results

To compare the algorithms fairly, every algorithm received the **same 20 random puzzles** for each room and level. The tables give averages. All 48 combinations of level, room and algorithm solved 20 out of 20 puzzles.

### Hard level

| Room | Algorithm | Moves | States explored | Time (ms) |
|------|-----------|------:|----------------:|----------:|
| Maze Chamber | BFS | 32.0 | 193 | 0.31 |
| Maze Chamber | DFS | 66.4 | 86 | 0.11 |
| Maze Chamber | Greedy | 34.0 | 36 | 0.06 |
| Maze Chamber | A\* | 32.0 | 141 | 0.27 |
| Locked Room | BFS | 39.0 | 299 | 0.41 |
| Locked Room | DFS | 101.2 | 126 | 0.20 |
| Locked Room | Greedy | 39.6 | 43 | 0.09 |
| Locked Room | A\* | 39.0 | 71 | 0.17 |
| Forgotten Tiles | BFS | 20.1 | 64,984 | 110.32 |
| Forgotten Tiles | DFS | 64,077.1 | 68,978 | 175.88 |
| Forgotten Tiles | Greedy | 36.8 | 215 | 1.33 |
| Forgotten Tiles | A\* | 20.1 | 979 | 6.20 |
| The Ancient Seal | BFS | 69.0 | 1,486 | 2.30 |
| The Ancient Seal | DFS | 231.6 | 316 | 0.56 |
| The Ancient Seal | Greedy | 90.0 | 535 | 1.80 |
| The Ancient Seal | A\* | 69.0 | 685 | 2.91 |

<details>
<summary><b>Easy level</b> (click to expand)</summary>

| Room | Algorithm | Moves | States explored | Time (ms) |
|------|-----------|------:|----------------:|----------:|
| Maze Chamber | BFS | 16.4 | 54 | 0.06 |
| Maze Chamber | DFS | 25.6 | 33 | 0.04 |
| Maze Chamber | Greedy | 19.2 | 21 | 0.03 |
| Maze Chamber | A\* | 16.4 | 40 | 0.08 |
| Locked Room | BFS | 19.8 | 88 | 0.13 |
| Locked Room | DFS | 36.2 | 48 | 0.07 |
| Locked Room | Greedy | 20.0 | 22 | 0.05 |
| Locked Room | A\* | 19.8 | 30 | 0.07 |
| Forgotten Tiles | BFS | 9.6 | 561 | 0.95 |
| Forgotten Tiles | DFS | 34,189.5 | 36,702 | 87.34 |
| Forgotten Tiles | Greedy | 16.8 | 60 | 0.38 |
| Forgotten Tiles | A\* | 9.6 | 19 | 0.12 |
| The Ancient Seal | BFS | 35.8 | 417 | 0.68 |
| The Ancient Seal | DFS | 75.2 | 96 | 0.17 |
| The Ancient Seal | Greedy | 43.4 | 160 | 0.53 |
| The Ancient Seal | A\* | 35.8 | 213 | 0.85 |

</details>

<details>
<summary><b>Medium level</b> (click to expand)</summary>

| Room | Algorithm | Moves | States explored | Time (ms) |
|------|-----------|------:|----------------:|----------:|
| Maze Chamber | BFS | 25.0 | 113 | 0.13 |
| Maze Chamber | DFS | 47.4 | 55 | 0.08 |
| Maze Chamber | Greedy | 27.2 | 29 | 0.08 |
| Maze Chamber | A\* | 25.0 | 75 | 0.15 |
| Locked Room | BFS | 32.6 | 181 | 0.25 |
| Locked Room | DFS | 61.8 | 86 | 0.13 |
| Locked Room | Greedy | 33.0 | 36 | 0.07 |
| Locked Room | A\* | 32.6 | 62 | 0.15 |
| Forgotten Tiles | BFS | 16.5 | 24,195 | 40.37 |
| Forgotten Tiles | DFS | 60,094.7 | 63,313 | 151.05 |
| Forgotten Tiles | Greedy | 29.8 | 196 | 1.18 |
| Forgotten Tiles | A\* | 16.5 | 287 | 1.84 |
| The Ancient Seal | BFS | 53.8 | 855 | 1.35 |
| The Ancient Seal | DFS | 128.6 | 171 | 0.29 |
| The Ancient Seal | Greedy | 66.4 | 319 | 1.09 |
| The Ancient Seal | A\* | 53.8 | 393 | 1.60 |

</details>

### What the numbers show

- **A\* and BFS always found the shortest path.** In all 12 combinations of level and room their average path lengths are identical, which confirms that the heuristics are admissible.
- **A\* explored far fewer states than BFS in the tile puzzle.** On Hard it expanded 979 boards on average against 64,984 for BFS, and needed about 6 ms instead of 110 ms.
- **Greedy explored the fewest states in the grid rooms but was not always optimal.** In the Hard Ancient Seal it explored 535 states but its paths were 90.0 moves long against 69.0 for A\*. In the tile puzzle its paths were 36.8 moves against 20.1.
- **DFS found very long paths.** In the Hard tile puzzle its average solution was more than 64,000 moves long, and in the Hard Ancient Seal 231.6 moves against 69.0 for A\*.
- **Larger levels cost more.** The number of explored states grows with the level for every algorithm, which shows that the levels differ in real search effort and not only in the settings.

> **Conclusion.** No single algorithm wins on every measure. BFS is optimal but expensive, DFS is cheap in memory but gives poor paths, Greedy is fast but not optimal, and A\* gives the shortest path with a modest number of explored states. A\* is therefore the default choice in the game.

---

## Testing

Testing combines **73 automated pytest tests** with end-to-end runs of the whole game. The automated tests check the algorithms on randomly generated puzzles with several random seeds, so a single lucky layout cannot hide a bug. Every path returned by an algorithm is verified step by step: each move must be a legal neighbour of the previous state and the last state must satisfy the goal test.

| Test group | Count | What it checks |
|------------|------:|----------------|
| Every algorithm solves every room at every level | 48 | 4 algorithms × 4 rooms × 3 levels, 3 random puzzles each, with legal-path check |
| A\* matches BFS | 4 | A\* path length equals the BFS optimum on 15 Hard puzzles per room |
| AI Solve finishes the room | 16 | Each algorithm completes each room on Hard and no life is lost |
| Key is required | 1 | Exit does not count as the goal without the key |
| All runes are required | 1 | Exit does not count as the goal with fewer than three runes |
| Losing a life resets the room | 1 | Lives drop from 3 to 2 and moves return to 0 |
| Hint limit | 1 | No more hints after the allowance is used |
| Ghost moves when the player stands still | 1 | The idle rule makes the ghost step |
| **Total** | **73** | **All 73 tests pass** |

### Scenario tests

| # | Scenario | Expected behaviour | Result |
|---|----------|--------------------|--------|
| 1 | Run BFS, DFS, Greedy and A\* on all rooms and levels | A legal path to the goal is returned every time | Pass |
| 2 | Compare A\* with BFS on 60 Hard puzzles | Equal path length (A\* is optimal) | Pass |
| 3 | Reach the exit of the Locked Room without the key | Room is not cleared | Pass |
| 4 | Reach the exit of the Ancient Seal with two runes | Room is not cleared | Pass |
| 5 | Ghost catches the explorer, time or moves run out | A life is lost and the same puzzle restarts | Pass |
| 6 | Ask for more hints than allowed | Message that no hints are left | Pass |
| 7 | Let each algorithm solve each room | Room is cleared and lives are unchanged | Pass |
| 8 | Stand still after the first move | Ghost steps by itself after the idle time | Pass |
| 9 | Clear all four rooms on Easy, Medium and Hard using AI Solve and Continue | Escape screen appears; next level unlocks | Pass |
| 10 | Open the browser version and play through all levels | No errors; screens and Continue button work | Pass |
| 11 | Close and reopen the game | Starts again at Easy with Medium and Hard locked | Pass |

---

## Issues found and improvements

| Issue | Improvement |
|-------|-------------|
| After AI Solve and Compare the player could not continue unless the room was solved by hand. | Added a Continue button (and the `Enter` key) on the comparison dashboard, the animation screen and the puzzle screen once an algorithm has solved the room. |
| Unlocked levels were remembered between launches. | Every launch now starts at Easy; the `F1` shortcut unlocks all levels for demonstration. |
| DFS solutions of the tile puzzle contain tens of thousands of moves, which would take far too long to replay. | The AI plays very long solutions several moves per frame, and the report explains the result. |
| The project page menu scrolled out of sight. | The navigation bar of the Streamlit page is now fixed and always clickable. |
| The browser game was too dark to read comfortably. | Darkness and vignette effects were removed and the screens now use the same night-sky style as the desktop game. |
| The browser version had no choice of algorithm, level or solving mode inside the game. | Added menu, algorithm, difficulty, room map and mode screens, and a Next level button after escaping. |

---

## Future work

- Add **Dijkstra** or **IDA\*** as further algorithms.
- More room types with different state spaces.
- A **two-player mode** in which the second player controls the ghost.
- Saving the player's best times and scores.

---

## Team

| Member | Roll number | Main responsibility |
|--------|-------------|---------------------|
| **Manhal Fida** | F25608057 | Game design, interface and deployment |
| **Shehla Gul** | F25608069 | AI algorithms, analysis and testing |

Both members planned the game, took part in testing and understand the complete program, including the algorithms, state representation, difficulty settings and tests.

**Submitted to:** Ma'am Nazia Wali, Instructor, Artificial Intelligence
**Institution:** National University of Technology (NUTECH), Islamabad
**Date:** December 2026

---

## Acknowledgements

Thanks to our instructor, Ma'am Nazia Wali, for the project brief and guidance. The game is built with [Python](https://www.python.org/), [Pygame](https://www.pygame.org/), [Streamlit](https://streamlit.io/) and [pytest](https://docs.pytest.org/).
