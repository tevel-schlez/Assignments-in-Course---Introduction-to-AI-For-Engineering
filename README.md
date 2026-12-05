# Assignments in Course: Introduction to AI for Engineering

Python coursework for **Introduction to Artificial Intelligence** (מבוא לבינה מלאכותית) at Ben-Gurion University of the Negev, Winter semester 2026–27 (תשפ"ז).

## About the Course

The course introduces the core ideas of artificial intelligence from an engineering point of view. It covers how to describe a problem as a search over states, and how to solve it with algorithms that are efficient and, where possible, optimal. The programming assignments in this repository cover:

- **State-space search:** representing problems as states, operators, an initial state and goal states.
- **Informed (heuristic) search:** A\*, admissible heuristics, and building better heuristics that expand fewer nodes without losing optimality.
- **Adversarial search (two-player games):** Minimax / Maximin, Alpha-Beta pruning, and depth-limited search with heuristic evaluation functions.

All assignments are written in Python and graded automatically with VPL on Moodle.

<!-- TODO: replace this section with the official course description from the BGU course catalog (course number, credits, syllabus). -->

## How I Work on This Repository

> **Authorship:** I write all of the solution code myself. I use [Claude Code](https://claude.com/claude-code) to **review** my code (finding bugs and suggesting improvements) and to help with documentation such as this README. It does not write the solutions.

> **Note:** I created this repository after Assignment 1 was already finished and submitted. Its code was added as a completed project, so the git history starts after that work was done. Assignment 2 is being developed inside the repository.

## Repository Structure

```text
.
├── flat_board_state/   # Assignment 1: Heuristic search (A*) for the "Flat Board" puzzle
└── iceSliders/         # Assignment 2: Game search (Minimax, Alpha-Beta) for "Ice Sliders"
```

Each folder has its own README with more detail, plus the original assignment PDF (in Hebrew).

---

## Assignment 1: Heuristic Search (Flat Board / לוח-שטוח)

**Folder:** [flat_board_state/](flat_board_state/) · **Due:** 23.11.26, 23:55 · **Status:** done and submitted · **Python:** 3.10

### The Puzzle

*Flat Board* is played on an `N × M` grid of walls, filled tiles and missing tiles (holes). Some filled tiles have a cube on them, and there are exactly as many cubes as holes.

On each turn the player picks one of four actions: **up, down, left or right**. **All cubes** try to slide one cell in that direction at the same time.

- A cube moves if the next cell is free: not a wall, and not another cube that cannot move.
- A cube stays in place if it would hit a wall, the edge of the board, or a cube that is blocked.
- A cube that slides into a hole fills it. The cube disappears and the cell becomes a filled tile.

**Goal:** fill every hole in as few moves as possible. The task is to implement **A\*** to find the shortest sequence of states that does this.

### State Space

The board is an `N × M` matrix with a value from 0 to 3 in each cell:

| Value | Meaning |
|-------|---------|
| `0` | Hole (missing tile) |
| `1` | Filled tile |
| `2` | Wall |
| `3` | Cube |

- **Initial state:** a given board.
- **Goal state:** a board with no holes.
- **Operators:** up, down, left, right. Every move costs 1.

Assumptions you may make:

1. The number of holes equals the number of cubes.
2. In the initial state, every cube sits on a filled tile.
3. The edges of the board act as walls, even when the last cell is not a wall.
4. The board is always a rectangle or a square.

### Tasks

1. **Complete the missing functions:**
   - `flat_board_state.py`: `is_goal_state` (static), `get_neighbors` (returns a list of `(state, cost)` tuples), `get_state_board` (returns the board as a list of lists, matching the input format).
   - `search.py`: `create_open_set`, `create_closed_set`, `add_to_open`, `open_not_empty`, `get_best`, `add_to_closed`, `duplicate_in_open`, `duplicate_in_closed`.
     The duplicate checks return `True` if a node with the same state and a `g` value less than or equal to `vn.g` already exists in that set.
2. **`base_heuristic`:** for each hole, find the shortest Manhattan distance from any cube to it. Return the **maximum** of these distances.
3. **`advanced_heuristic`:** a heuristic that improves on the base heuristic (in runtime or in the number of nodes generated or expanded) while **keeping the solution optimal**.

**Bonus (2 points each, toward the final grade):** fastest average runtime on the part-3 tests; fastest runtime with the course's own `search` implementation; fewest nodes generated; fewest nodes expanded. All tests must pass for a submission to qualify.

### Submission

A zip of `heuristics.py`, `flat_board_state.py`, `search.py` and `search_node.py`, uploaded to VPL on Moodle. You get 5 graded attempts; ungraded basic test runs are unlimited.

---

## Assignment 2: Game Search (Ice Sliders)

**Folder:** [iceSliders/](iceSliders/) · **Due:** 07.12.26, 23:55 · **Status:** in progress

### The Game

*Ice Sliders* is a two-player game on an `m × n` board. Each player has one piece on a starting cell. On a turn, a player moves their piece up, down, left or right.

- As soon as a piece starts moving, the cell it stood on **shatters** and can never be stepped on again.
- The piece keeps sliding in the chosen direction until:
  1. the next cell is shattered,
  2. it reaches the edge of the board, or
  3. the next cell holds the other player's piece.
- A piece cannot jump over a shattered cell or the other piece, and it cannot stop partway.

**Goal:** leave the opponent with no legal moves before you run out of moves yourself. Given both starting positions, the algorithms compute the **maximin value** of the game.

### Tasks

1. **Alpha-Beta pruning** in `alpha_beta_iceSliders.py`. Minimax and Maximin are provided in `minimax_iceSliders.py`. The Alpha-Beta file starts as a copy of them and must be changed to use Alpha-Beta pruning. When a branch is pruned, return `v, None`, because the program also tracks the best move for the player expanding the tree. You may change the function signatures if needed.
2. **Heuristic Alpha-Beta** in `heuristic_alpha_beta_iceSliders.py`: the same Alpha-Beta changes, plus a heuristic evaluation for non-terminal nodes so larger game trees can be searched with a depth limit. Complete `base_heuristic` in `heuristics.py` so it always returns `p1_moves - p2_moves` (player 1's legal moves minus player 2's), no matter whose turn it is.
3. **Advanced heuristic (bonus)** in `advanced_heuristic`. A tournament between submissions uses it to choose every move, and the winning team gets **2 bonus points** on the final grade.

Minimax can only solve small boards. Alpha-Beta handles somewhat larger ones. Larger boards need a heuristic and a limited search depth.

### Submission

A zip of exactly three files: `heuristics.py`, `alpha_beta_iceSliders.py` and `heuristic_alpha_beta_iceSliders.py`, uploaded to Moodle. You get 5 submissions, each with immediate feedback.

---

## Running the Code

```bash
# Assignment 1 (Python 3.10)
cd flat_board_state
python main.py

# Assignment 2 (needs NumPy)
cd iceSliders
pip install numpy
python game_engine.py
```

## Academic Integrity

Both assignments are pair work and are checked by plagiarism software. This repository is a record of my own work. Please don't copy it for your own submission.
