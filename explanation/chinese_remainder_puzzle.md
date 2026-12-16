# Genetic Algorithm: Chinese Remainder Puzzle

## Exercise

Use a Genetic Algorithm (GA) to find an integer $x$ between 0 and 127 that satisfies:

$$
x \bmod 3 = 2,\qquad
x \bmod 5 = 3,\qquad
x \bmod 7 = 2
$$

The fitness of a chromosome is the number of these three conditions that it satisfies. Larger fitness is better, and a fitness of 3 is an exact solution.

The Python implementation is stored separately at [`../code/chinese_remainder_puzzle.py`](../code/chinese_remainder_puzzle.py). This document explains the program; it intentionally does not reproduce the full source code.

## 1. Problem representation

A 7-bit binary string can represent every integer from 0 to 127:

| Binary chromosome | Decimal value $x$ |
|:-----------------:|------------------:|
| `0000000` | 0 |
| `0010111` | 23 |
| `1000000` | 64 |
| `1111111` | 127 |

Each binary string is a chromosome, and each bit is a gene. The program decodes a chromosome using Python's binary conversion:

$$0010111_2=23_{10}$$

## 2. Fitness

For a decoded integer $x$, the fitness starts at 0 and gains 1 point for each satisfied condition:

| Condition | Points awarded when true |
|------------|-------------------------|
| $x \bmod 3 = 2$ | 1 |
| $x \bmod 5 = 3$ | 1 |
| $x \bmod 7 = 2$ | 1 |

Therefore:

$$
\text{fitness}(x)=
\begin{cases}
3 & \text{if all conditions are satisfied}\\
2 & \text{if two conditions are satisfied}\\
1 & \text{if one condition is satisfied}\\
0 & \text{if no condition is satisfied}
\end{cases}
$$

For $x=23$:

$$23 \bmod 3=2,\qquad 23 \bmod 5=3,\qquad 23 \bmod 7=2$$

so its fitness is 3.

## 3. GA parameters

| Parameter | Value | Meaning |
|-----------|------:|---------|
| Population size | 20 | Chromosomes in each generation |
| Chromosome length | 7 bits | Represents integers from 0 to 127 |
| Generations | 50 | Number of evolutionary iterations |
| Mutation rate | 0.1 | Probability that each bit is flipped |

## 4. Initial population

The program creates 20 random chromosomes. Each chromosome contains seven independently generated bits, for example:

```text
1011010
0010111
1110001
```

## 5. Main steps of the Genetic Algorithm

### Step 1: Decode and evaluate

The population is decoded and evaluated using the three remainder conditions. The chromosome with the highest fitness is the best chromosome in the current generation.

### Step 2: Selection --- Roulette Wheel Selection

The program gives every chromosome a selection weight:

$$
\text{weight}=\text{fitness}+1
$$

The `+1` is necessary so even a chromosome with fitness 0 has a positive selection weight. Chromosomes with higher fitness are more likely to be selected.

Roulette-wheel selection creates a list of two parents. It chooses from the old population with replacement, so the same chromosome can be selected as a parent more than once.

### Step 3: Crossover --- Single-point crossover

The program randomly chooses a split point between bit positions 1 and 6. It exchanges the suffixes of the two parents to create two children.

For example, with:

- Parent 1: `0010|111`
- Parent 2: `1011|010`

the crossover operation produces:

- Child 1: `0010010`
- Child 2: `1011111`

The actual parents and crossover point are chosen randomly during execution.

### Step 4: Mutation --- Bit-flip mutation

Each bit in a child is independently considered for mutation. A bit has a 10% chance of being flipped:

- `0` becomes `1`
- `1` becomes `0`

Mutation introduces random variation and can create new candidate values.

### Step 5: Elitism

The best chromosome in the current population is copied unchanged into the next population. This prevents the best solution found during the search from being lost during crossover or mutation.

The remaining positions are filled with pairs of mutated children until the new population has at least 20 chromosomes. The final population is truncated to exactly 20 chromosomes.

### Step 6: Repeat and report

The program repeats the process for 50 generations and prints the best chromosome in each generation. After the final generation, it prints the final chromosome, its decimal value, all three remainders, and its fitness.

## 6. Final result

The conditions can be solved simultaneously using the Chinese Remainder Theorem. The moduli 3, 5, and 7 are pairwise coprime, and their product is:

$$3 \times 5 \times 7=105$$

Therefore, every solution is spaced by 105:

$$x=23+105k,\qquad k\in\mathbb Z$$

Within the range $0 \leq x \leq 127$, the only solution is:

| Chromosome | Decimal $x$ | $x\bmod3$ | $x\bmod5$ | $x\bmod7$ | Fitness |
|:----------:|------------:|----------:|----------:|----------:|--------:|
| `0010111` | 23 | 2 | 3 | 2 | 3 |

The exhaustive range check is also useful: $23$ is the unique answer between 0 and 127.

**Important:** A Genetic Algorithm is stochastic. The program may find a chromosome with fitness 3 or end with a lower-fitness chromosome depending on the random initial population and operations.

## 7. How to run the exercise

Organize the files in these separate folders:

```text
Genetic Algorithm/
├── code/
│   └── chinese_remainder_puzzle.py
└── explanation/
    └── chinese_remainder_puzzle.md
```

To run the program, open a terminal in the `Genetic Algorithm` folder and execute:

```bash
python code/chinese_remainder_puzzle.py
```

## 8. Points to remember

- A chromosome represents one integer between 0 and 127.
- Seven bits are enough to represent the entire search range.
- Fitness is the number of satisfied remainder conditions; larger is better.
- A fitness of 3 is an exact solution.
- Roulette-wheel selection favors chromosomes with higher fitness.
- Single-point crossover combines parts of two parent chromosomes.
- Bit-flip mutation creates random variation.
- Elitism preserves the best chromosome found so far.
- The unique answer in the required range is $x=23$.
