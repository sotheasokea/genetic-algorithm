# Genetic Algorithm: Maximum Alternation

## Exercise

Implement a Genetic Algorithm (GA) in Python that evolves a 16-bit string with as many adjacent changes as possible.

The Python implementation is stored separately at [`../code/maximum_alternation.py`](../code/maximum_alternation.py). This document explains the exercise and the program; it does not reproduce the full source code.

## 1. Problem representation

Each possible solution is a 16-bit chromosome stored as a string of `0` and `1` characters. Each bit is a gene.

For example:

```text
0101010101010101
```

The program also converts a chromosome to an integer with `int(chromosome, 2)`, but decoding is not needed to calculate the alternation fitness.

## 2. Fitness

The fitness is the number of adjacent pairs that contain different bits:

$$
\operatorname{fitness}(c)=
\sum_{i=1}^{15}
\begin{cases}
1 & \text{if } c_i \ne c_{i-1}\\
0 & \text{otherwise}
\end{cases}
$$

A larger fitness is better. A 16-bit chromosome has 15 adjacent pairs, so the maximum possible fitness is 15.

For example:

| Chromosome | Adjacent changes | Fitness |
|:----------:|-----------------:|--------:|
| `0101010101010101` | 15 | 15 |
| `1010101010101010` | 15 | 15 |
| `0000000000000000` | 0 | 0 |
| `0000000000000001` | 1 | 1 |

The first two chromosomes are both optimal. They have the same fitness because both alternate at every position.

The exercise asks for maximum alternation, not the maximum decoded number. Therefore, `0101010101010101` and `1010101010101010` are equally valid answers. The current GA does not add a tie-breaker that prefers one of them.

## 3. GA parameters

| Parameter | Value | Meaning |
|-----------|------:|---------|
| Population size | 100 | Number of chromosomes in each generation |
| Chromosome length | 16 bits | Number of genes in each chromosome |
| Generations | 500 | Number of evolutionary iterations |
| Mutation rate | 0.01 | Probability that each bit is flipped |

## 4. Main steps of the Genetic Algorithm

### Step 1: Create the initial population

The program creates 100 random chromosomes. Each chromosome contains 16 independently selected `0` or `1` bits.

### Step 2: Evaluate fitness

The program compares each bit with its preceding bit. Every difference adds one point.

For `0101010101010101`, every adjacent pair differs, so the fitness is 15. For `0000000000000000`, every adjacent pair is equal, so the fitness is 0.

### Step 3: Tournament selection

Tournament selection randomly samples three chromosome indices from the population. It compares their fitness values and returns the chromosome with the highest fitness.

Two parents are selected independently for each crossover operation. The same chromosome can be selected more than once.

### Step 4: Single-point crossover

A random crossover point is selected between bit positions 1 and 15. The two parents exchange the parts after that point.

For example, with a shorter chromosome and a crossover point after the fourth bit:

- Parent 1: `0101|0101`
- Parent 2: `1010|1010`

After crossover:

- Child 1: `01011010`
- Child 2: `10100101`

The actual chromosomes and crossover point are selected randomly by the program.

### Step 5: Bit-flip mutation

Each bit in a child has a 1% chance of being flipped:

- `0` becomes `1`.
- `1` becomes `0`.

Mutation adds variation and can introduce a different alternation pattern.

### Step 6: Elitism

The best chromosome in the current population is copied unchanged into the next population. This protects the best solution found so far from being lost during crossover or mutation.

### Step 7: Replace the population

The new population starts with the elite chromosome. The program adds two children at a time until it has at least 100 chromosomes, then keeps the first 100.

The new population replaces the old population. The algorithm repeats the process for 500 generations.

## 5. Final result

The theoretical maximum fitness is 15. The two completely alternating 16-bit strings are:

```text
0101010101010101
1010101010101010
```

Both have fitness 15. A run may print either one because they are tied.

The GA is stochastic, so the initial population, tournament samples, crossover points, and mutations are random. The program may reach the optimum, but a particular run is not guaranteed to find it.

## 6. How to run the exercise

Organize the files in these separate folders:

```text
Genetic Algorithm/
├── code/
│   └── maximum_alternation.py
└── explanation/
    └── maximum_alternation.md
```

To run the program, open a terminal in the `Genetic Algorithm` folder and execute:

```bash
python code/maximum_alternation.py
```

## 7. Points to remember

- A chromosome is a 16-bit string.
- Fitness counts adjacent pairs with different bits.
- A fitness of 15 is the maximum.
- Both alternating patterns are equally optimal.
- The exercise does not require preferring the larger decoded number.
- Tournament selection favors higher-fitness chromosomes.
- Crossover combines parts from two parents.
- Mutation introduces random bit changes.
- Elitism preserves the best chromosome found in the current population.
