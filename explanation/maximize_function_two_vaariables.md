# Genetic Algorithm: Maximizing a Function of Two Variables

## Exercise

Implement a Genetic Algorithm (GA) in Python to find the maximum value of:

$$f(x,y)=x^2-xy+y^2, \qquad 0 \leq x \leq 15, \quad 0 \leq y \leq 15$$

where $x$ and $y$ are integers.

The Python implementation is stored separately at [../code/maximize_function_two_variables.py](../code/maximize_function_two_variables.py). This document explains the program; it intentionally does not reproduce the full source code.

## 1. Problem representation

A 4-bit binary string can represent every integer from 0 to 15, so each variable needs 4 bits. One chromosome has 8 bits:

- The **first 4 bits** represent $x$.
- The **last 4 bits** represent $y$.

$$\underbrace{1001}_{x}\;\underbrace{0101}_{y}$$

For example, the chromosome `10010101` is split into `1001` and `0101`, so $x=9$ and $y=5$. In the program, a chromosome is stored as a list of integers, for example `[1, 0, 0, 1, 0, 1, 0, 1]`.

The objective function is also used as the fitness function:

$$\text{fitness}(x,y)=x^2-xy+y^2$$

Because the objective is to maximize the function, a larger fitness value means a better candidate solution. For $x=9$ and $y=5$:

$$f(9,5)=81-45+25=61$$

## 2. GA parameters

| Parameter         | Value  | Meaning                                  |
|-------------------|-------:|------------------------------------------|
| Population size   | 6      | Number of chromosomes in each generation |
| Chromosome length | 8 bits | 4 bits for $x$ and 4 bits for $y$        |
| Generations       | 20     | Number of evolutionary iterations        |
| Mutation rate     | 0.02   | Probability that each bit is flipped     |

The mutation rate of 0.02 means each bit has a 2% chance of changing from `0` to `1` or from `1` to `0` whenever mutation is applied.

## 3. Initial population

The program generates the initial population randomly: each of the 6 chromosomes has 8 genes, and each gene is randomly `0` or `1`.

## 4. Main steps of the Genetic Algorithm

### Step 1: Decode the chromosome

The chromosome is split into two 4-bit parts, and each part is converted into a decimal integer. For example:

$$1001_2=9_{10}, \qquad 0101_2=5_{10}$$

The decoded values $x$ and $y$ are then passed to the fitness function.

### Step 2: Evaluate fitness

The program decodes each chromosome and calculates $f(x,y)$. The algorithm compares fitness values to identify the best chromosome in the population.

### Step 3: Selection --- Roulette Wheel Selection

The program uses `random.choices()` with each chromosome's fitness as its selection weight. Two parents are selected for each mating operation.

A chromosome with higher fitness has a greater probability of being selected. The fitness is 0 only when $x=y=0$ (the chromosome `00000000`), and such a chromosome has no chance of being selected while the total population fitness is positive.

The selection samples from the old population and does not remove anything from it, so the same chromosome can be chosen as a parent more than once.

### Step 4: Crossover --- Single-point crossover

A random crossover point is selected between bit positions 1 and 7. The two parents exchange the portions after that point to produce two children.

For example, if the parents are:

- Parent 1: `100|10101`
- Parent 2: `011|01110`

After crossover:

- Child 1: `10001110`
- Child 2: `01110101`

The crossover point can fall inside the $x$ part or inside the $y$ part, so a child can get part of its $x$ from one parent and the rest from the other parent. This is allowed, because any 8-bit string is still a valid chromosome. The actual parents and crossover point are chosen randomly by the program.

### Step 5: Mutation --- Bit-flip mutation

Each bit in a child is independently checked against the mutation rate. If a bit is selected, it is flipped: `0` becomes `1` and `1` becomes `0`.

Mutation introduces variation into the population and can help the algorithm explore solutions that were not present among the parents.

### Step 6: Elitism

At the start of each generation, the current best chromosome is copied directly into the new population. This prevents the best solution found so far from being lost through crossover or mutation.

### Step 7: Replace the population and report progress

The children are added to a separate list called the new population. It starts with the elite chromosome, and children are added two at a time until it has at least 6 chromosomes. Because 1 elite plus pairs of children gives an odd number, the program creates 7 and keeps the first 6.

The new population then **replaces the whole old population**. The parents are not kept unless they were copied by elitism.

The program then finds and prints the best chromosome of the new population, with its decoded $x$ and $y$ and its fitness. The algorithm repeats these steps for 20 generations.

## 5. Final result

After the last generation, the program prints the best chromosome, its decoded $x$ and $y$, and its fitness.

The function $x^2-xy+y^2$ is largest at the corners of the range, and the maximum value is 225:

| Chromosome | $x$ | $y$ | $f(x,y)$ |
|:----------:|----:|----:|---------:|
| `11110000` | 15  | 0   | 225      |
| `00001111` | 0   | 15  | 225      |
| `11111111` | 15  | 15  | 225      |

$$f(15,0)=225, \qquad f(0,15)=225, \qquad f(15,15)=225-225+225=225$$

There are three optimal chromosomes, so a run is successful if it ends with any of them.

**Important:** A Genetic Algorithm is stochastic. The program may find a good solution without finding the optimum in every run, because the initial population, parent selection, crossover points and mutation are all random.

## 6. How to run the exercise

Organize the files in these separate folders:

```text
Genetic Algorithm/
├── code/
│   └── maximize_function_two_variables.py
└── explanation/
    └── maximize_function_two_vaariables.md
```

To run the program, open a terminal in the `Genetic Algorithm` folder and execute:

```bash
python code/maximize_function_two_variables.py
```

## 7. Points to remember

- A chromosome represents one pair $(x,y)$.
- The first 4 bits give $x$ and the last 4 bits give $y$.
- Decoding splits the chromosome and converts each part to an integer.
- Fitness is the value of $f(x,y)$.
- Selection favors chromosomes with higher fitness.
- Crossover combines information from two parents and can cut through the $x$ or $y$ part.
- Mutation introduces random changes.
- Elitism keeps the best chromosome in the next generation.
- The new population replaces the old one completely.
