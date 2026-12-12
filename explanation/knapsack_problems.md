# Genetic Algorithm: 0/1 Knapsack Problem

## Exercise

Implement a Genetic Algorithm (GA) in Python to solve a 0/1 knapsack problem.

There are 8 items. Each item has a weight and a value, and each item can be taken **at most once**. The knapsack can carry a total weight of at most 35. The goal is to choose the items that give the **maximum total value**.

| Item | Weight | Value |
|:----:|-------:|------:|
| 1    | 12     | 24    |
| 2    | 7      | 13    |
| 3    | 11     | 23    |
| 4    | 8      | 15    |
| 5    | 9      | 16    |
| 6    | 6      | 11    |
| 7    | 5      | 9     |
| 8    | 14     | 28    |

The Python implementation is stored separately at [../code/knapsack_problems.py](../code/knapsack_problems.py). This document explains the program; it intentionally does not reproduce the full source code.

## 1. Problem representation

Each solution is an 8-bit chromosome. Gene $i$ says whether item $i$ is taken:

- `1` means the item is in the knapsack.
- `0` means the item is not in the knapsack.

For example, `10100000` means items 1 and 3 are taken.

For a chromosome with genes $g_1, \dots, g_8$, weights $w_i$ and values $v_i$:

$$\text{total weight}=\sum_{i=1}^{8} g_i w_i, \qquad \text{total value}=\sum_{i=1}^{8} g_i v_i$$

A chromosome is **valid** only if its total weight is at most 35.

The fitness function is the total value, but only for valid chromosomes:

$$
\text{fitness}=
\begin{cases}
\text{total value}, & \text{total weight} \leq 35 \\
0, & \text{total weight} > 35
\end{cases}
$$

For example:

| Chromosome | Items taken | Total weight | Total value | Fitness |
|:----------:|:-----------:|-------------:|------------:|--------:|
| `10100000` | 1, 3        | 23           | 47          | 47      |
| `11110000` | 1, 2, 3, 4  | 38           | 72          | 0 (too heavy) |

The weight is **not** the fitness. It is only used to check whether the chromosome is allowed.

## 2. GA parameters

| Parameter         | Value  | Meaning                                  |
|-------------------|-------:|------------------------------------------|
| Population size   | 10     | Number of chromosomes in each generation |
| Chromosome length | 8 bits | One bit for each item                    |
| Generations       | 50     | Number of evolutionary iterations        |
| Mutation rate     | 0.01   | Probability that each bit is flipped     |
| Maximum weight    | 35     | Capacity of the knapsack                 |

## 3. Initial population

The program generates the initial population randomly: each of the 10 chromosomes has 8 genes, and each gene is randomly `0` or `1`.

Some random chromosomes will be heavier than 35. This is allowed. They are not removed; they simply receive fitness 0.

## 4. Main steps of the Genetic Algorithm

### Step 1: Evaluate fitness

For each chromosome, the program calculates the total weight and the total value, then applies the fitness rule from Section 1. The algorithm uses these values to find the best chromosome in the population.

### Step 2: Selection --- Roulette Wheel Selection

The program uses `random.choices()` with each chromosome's fitness as its selection weight. Two parents are selected for each mating operation.

A chromosome with higher fitness has a greater probability of being selected. A chromosome with fitness 0 has no chance of being selected while the total population fitness is positive.

If **every** chromosome has fitness 0, the weights would add up to 0 and `random.choices()` would fail. In this case the program selects the parents randomly with equal probability.

The selection samples from the old population and does not remove anything from it, so the same chromosome can be chosen as a parent more than once.

### Step 3: Crossover --- Single-point crossover

A random crossover point is selected between bit positions 1 and 7. The two parents exchange the portions after that point to produce two children.

For example, if the parents are:

- Parent 1: `111|00010`
- Parent 2: `000|11101`

After crossover:

- Child 1: `11111101`
- Child 2: `00000010`

The example illustrates the operation; the actual parents and crossover point are chosen randomly by the program.

### Step 4: Mutation --- Bit-flip mutation

Each bit in a child is independently checked against the mutation rate. If a bit is selected, it is flipped: `0` becomes `1` and `1` becomes `0`.

Mutation introduces variation and can help the algorithm find item combinations that were not present among the parents.

### Step 5: Elitism

At the start of each generation, the current best chromosome is copied directly into the new population. This prevents the best solution found so far from being lost through crossover or mutation.

### Step 6: Replace the population and report progress

The children are added to a separate list called the new population. The new population starts with the elite chromosome, and children are added two at a time until it has at least 10 chromosomes. Because 1 elite plus pairs of children gives an odd number, the program creates 11 and keeps the first 10.

The new population then **replaces the whole old population**. The parents are not kept unless they were copied by elitism.

The program then finds and prints the best chromosome of the new population, together with its total weight and fitness. The algorithm repeats these steps for 50 generations.

## 5. Final result

After the last generation, the program prints the best chromosome, its total weight, and its fitness (total value).

The search space is small: there are only $2^8=256$ possible chromosomes. Checking them gives the theoretical optimum:

| Item            | Value      |
|-----------------|-----------:|
| Chromosome      | `11100010` |
| Items taken     | 1, 2, 3, 7 |
| Total weight    | 35         |
| Maximum fitness | 69         |

$$24+13+23+9=69, \qquad 12+7+11+5=35$$

**Important:** A Genetic Algorithm is stochastic. The program may find a good solution without finding the optimum in every run, because the initial population, parent selection, crossover points and mutation are all random.

## 6. How to run the exercise

Organize the files in these separate folders:

```text
Genetic Algorithm/
├── code/
│   └── knapsack_problems.py
└── explanation/
    └── knapsack_problems.md
```

To run the program, open a terminal in the `Genetic Algorithm` folder and execute:

```bash
python code/knapsack_problems.py
```

## 7. Points to remember

- A chromosome represents one possible set of items.
- A gene is one bit: the item is taken (`1`) or not taken (`0`).
- Fitness is the total value, not the total weight.
- The weight is only used to check whether a chromosome is valid.
- Chromosomes that are too heavy get fitness 0.
- Selection favors chromosomes with higher fitness.
- Crossover combines information from two parents.
- Mutation introduces random changes.
- Elitism keeps the best chromosome in the next generation.
- The new population replaces the old one completely.
