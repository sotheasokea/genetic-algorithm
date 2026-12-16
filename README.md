# Genetic Algorithm Learning Repository

This repository is a collection of small Python programs for learning about genetic algorithms (GAs). Each example applies the same general evolutionary approach to a different problem, making it easier to see how a GA represents candidate solutions, evaluates them, and improves a population over multiple generations.

## What is a genetic algorithm?

A genetic algorithm is a search method inspired by natural selection. It works with a population of candidate solutions and typically repeats these steps:

1. **Represent solutions** as chromosomes, such as bit strings or groups of values.
2. **Evaluate fitness** to measure how well each solution meets the goal.
3. **Select parents**, favoring candidates with better fitness.
4. **Create offspring** by combining parents through crossover.
5. **Introduce variation** through mutation.
6. **Form the next generation**, sometimes preserving the best candidates with elitism.

The exact representation, fitness function, and GA settings depend on the problem. The examples are intended for learning and experimentation, not as production optimization tools.

## Repository structure

```text
Genetic Algorithm/
├── code/          # Python implementations
├── explanation/   # Explanations of the examples
└── README.md
```

## Examples

Each explanation describes the problem, chromosome representation, fitness function, and the main GA operations.

| Example | Description |
|---------|-------------|
| [First example](explanation/first_example.md) | Introductory genetic algorithm example |
| [One Max and Zero Max](explanation/one_max_and_zero_max.md) | Maximizing or minimizing the number of 1 bits |
| [Target string](explanation/target_string.md) | Evolving a candidate string toward a target |
| [No adjacent ones](explanation/no_adjacent_one.md) | Searching for a bit string without adjacent 1s |
| [Maximize a function of two variables](explanation/maximize_function_two_vaariables.md) | Using a GA to search for values that maximize a function |
| [Closest square](explanation/closest_squared.md) | Finding an integer whose square is close to a target |
| [Quadratic equation roots](explanation/quadratic_equation_roots.md) | Applying a GA to search for equation roots |
| [Pythagorean triple](explanation/pythagorean_triple.md) | Searching for values that satisfy the Pythagorean relationship |
| [Largest rectangle](explanation/largest_rectangle.md) | A geometry-focused optimization example |
| [Knapsack problem](explanation/knapsack_problems.md) | Choosing items under a weight limit |
| [Coin change](explanation/coin_change.md) | Making a target amount with as few coins as possible |
| [Chinese remainder puzzle](explanation/chinese_remainder_puzzle.md) | Finding an integer that satisfies three simultaneous remainder conditions |
| [Binary palindrome](explanation/binary_palindrome.md) | Evolving a 12-bit palindrome with exactly six ones |

Implementations are in the matching files under [`code/`](code/).

## Requirements

- Python 3
- No third-party packages are required by the example scripts; they use Python's standard library.

## Running an example

Run commands from the repository root. For example:

```bash
python code/coin_change.py
```

Replace `coin_change.py` with another script in the `code/` directory to run a different example. Each script is independent.

## Notes

- Genetic algorithms are stochastic: different runs can produce different results.
- A GA may find a good solution without finding the global optimum.
- The result depends on the chromosome representation, fitness function, population size, selection method, crossover, mutation, and number of generations.
- Try changing these settings and observing how the search behaves. When possible, compare the GA's result with an exhaustive search to understand whether it found an optimum.
