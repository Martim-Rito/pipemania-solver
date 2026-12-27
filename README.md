# Pipe Mania Solver

A Python-based solver for the Pipe Mania puzzle, developed as part of the Artificial Intelligence course at Instituto Superior Técnico (2023/2024).

The objective is to find pipe orientations that produce a fully connected network without open connections.

## Solution Approach

The solver combines three main techniques:

- **Constraint Propagation:** Determines mandatory pipe orientations before initiating the search, reducing the search space.
- **Depth-First Search (DFS):** Explores valid orientations while respecting neighbouring constraints and avoiding redundant exploration caused by different rotation orders.
- **Graph Connectivity:** Validates that all pipes form a single connected network without leaks.

## Performance

- 18/18 test instances with reference solutions passed.
- Successfully tested on boards ranging up to 50 × 50.
- All 18 instances completed in under one second each during local testing with Python 3.12.3.

## Technologies

- Python
- NumPy
- Search Algorithms
- Constraint Propagation
- Graph Traversal

## Getting Started

Install the dependency:

```bash
pip install numpy
```

Run the solver with an input board:

```bash
python3 pipe.py < inputs/teacher_tests1_9/test-01.txt
```

## Repository Structure

| File | Description |
|---|---|
| `pipe.py` | Core solver and problem formulation |
| `search.py` | Search algorithm framework |
| `utils.py` | Supporting utility functions |
| `inputs/` | Test instances |
| `plan.txt` | Project design notes |
| `objFunc.txt` | Goal verification design notes |

## Authors

- Martim Rito
- Eduardo Palricas

Developed at Instituto Superior Técnico, University of Lisbon.

## Acknowledgements

The search framework and utility functions were provided as course material, adapted from [AIMA Python](https://github.com/aimacode/aima-python).
