# Genetic Algorithm: Maximizing $f(x)=3x^2$

## Exercise

Implement a Genetic Algorithm (GA) in Python to find the maximum value
of:

$$f(x)=3x^2, \qquad 0 \leq x \leq 31$$

The Python implementation is stored separately at
[../code/first_example.py](../code/first_example.py). This document explains the program; it
intentionally does not reproduce the full source code.

## 1. Problem representation

The search range contains the integers from 0 to 31. A 5-bit binary
string can represent every integer in this range:

-   `00000` represents 0.
-   `00001` represents 1.
-   `00101` represents 5.
-   `11111` represents 31.

Each binary string is a **chromosome**, and each bit is a **gene**.

The objective function is also used as the fitness function:

$$\operatorname{fitness}(x)=3x^2$$

Because the objective is to maximize the function, a larger fitness
value means a better candidate solution.

## 2. GA parameters

The program sets the following parameters:

| Parameter         | Value  | Meaning                                  |
|-------------------|-------:|------------------------------------------|
| Population size   | 6      | Number of chromosomes in each generation |
| Chromosome length | 5 bits | Number of bits used to represent $x$     |
| Generations       | 10     | Number of evolutionary iterations        |
| Mutation rate     | 0.02   | Probability that each bit is flipped     |

The mutation rate of 0.02 means each bit has a 2% chance of changing
from `0` to `1` or from `1` to `0` whenever mutation is applied.

## 3. Initial population

Instead of generating random chromosomes (use this method is also fine), the program starts with a
manually selected population:

| Chromosome | Decimal ($x$) | Fitness ($3x^2$) |
|:----------:|--------------:|-----------------:|
| `00000`    | 0             | 0                |
| `00001`    | 1             | 3                |
| `00010`    | 2             | 12               |
| `00011`    | 3             | 27               |
| `00100`    | 4             | 48               |
| `00101`    | 5             | 75               |

This makes the starting population predictable and easier to inspect.
The initial best chromosome is `00101`, which represents $x=5$ and has
fitness 75.

## 4. Main steps of the Genetic Algorithm

### Step 1: Decode the chromosome

The binary chromosome is converted into a decimal integer. For example:

$$01101_2 = 13_{10}$$

The decoded value is then passed to the fitness function.

### Step 2: Evaluate fitness

For $x=13$:

$$f(13)=3(13)^2=507$$

The algorithm compares fitness values to identify the best chromosome in
the population.

### Step 3: Selection --- Roulette Wheel Selection

The program uses `random.choices()` with each chromosome's fitness as
its selection weight.

A chromosome with higher fitness has a greater probability of being
selected as a parent. Two parents are selected for each mating
operation.

In this particular implementation, a chromosome with fitness 0 has no
chance of being selected while the total population fitness is positive.

### Step 4: Crossover --- Single-point crossover

A random crossover point is selected between bit positions 1 and 4. The
two parent chromosomes exchange the portions after that point to produce
two children.

For example, if the parents are:

-   Parent 1: `001|01`
-   Parent 2: `110|10`

After crossover:

-   Child 1: `00110`
-   Child 2: `11001`

The example illustrates the operation; the actual parents and crossover
point are chosen randomly by the program.

### Step 5: Mutation --- Bit-flip mutation

Each bit in a child is independently checked against the mutation rate.

If a bit is selected for mutation:

-   `0` changes to `1`.
-   `1` changes to `0`.

Mutation introduces variation into the population and can help the
algorithm explore solutions that were not present among the parents.

### Step 6: Elitism

At the start of each generation, the current best chromosome is copied
directly into the new population:

-   This is called **elitism**.
-   It helps prevent the best solution found so far from being lost
    through crossover or mutation.

The program then creates children until the new population reaches six
chromosomes.

### Step 7: Replace the population and report progress

The newly created population replaces the previous population. The
program then finds and prints the best chromosome in this new
generation.

Therefore, each printed generation result describes the population
**after** selection, crossover, mutation, and replacement for that
iteration.

The algorithm repeats these steps for 10 generations.

## 5. Final result

After the generation loop finishes, the program finds the best
chromosome in the final population and prints its binary representation,
decimal value, and fitness.

The theoretical maximum over the specified range is at $x=31$:

$$f(31)=3(31)^2=3(961)=2883$$

The chromosome representing this value is:

$$31_{10}=11111_2$$

Thus, the theoretical optimum is:

| Item            | Value   |
|-----------------|--------:|
| Chromosome      | `11111` |
| $x$             | 31      |
| Maximum fitness | 2883    |

**Important:** A Genetic Algorithm is stochastic. The program may find a
good solution without finding the theoretical optimum in every run. Its
result can vary because parent selection, crossover points, and mutation
are random. Ten generations and a small population of six may not
provide enough exploration to reliably reach `11111`.

## 6. How to run the exercise

Organize the files in these separate folders:

```text
Genetic Algorithm/
├── code/
│   └── first_example.py
└── explanation/
    └── first_example.md
```

The Python source file is located at
[../code/first_example.py](../code/first_example.py) relative to this Markdown file.

To run the program, open a terminal in the `Genetic Algorithm` folder
and execute:

```bash
python code/first_example.py
```

The source code is maintained separately in
[code/first_example.py](../code/first_example.py); refer to that file for the implementation.

## 7. Points to remember

-   A chromosome represents one possible solution.
-   A gene is one bit in the chromosome.
-   Decoding converts a binary chromosome into the value of $x$.
-   Fitness measures how good a candidate solution is.
-   Selection favors chromosomes with higher fitness.
-   Crossover combines information from two parents.
-   Mutation introduces random changes.
-   Elitism preserves the best chromosome when creating the next
    generation.
-   The printed best result for each generation is measured after the
    new population has been formed.
