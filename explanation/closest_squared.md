# Genetic Algorithm: Closest Square to 200

## Exercise

Implement a Genetic Algorithm (GA) in Python to find an integer $x$ between 0 and 31 whose square is as close as possible to 200:

$$\text{minimize } |x^2-200|, \qquad 0 \leq x \leq 31$$

The Python implementation is stored separately at [`../code/closest_squared.py`](../code/closest_squared.py). This document explains the program; it intentionally does not reproduce the full source code.

## 1. Problem representation

The search range contains the integers from 0 to 31. A 5-bit binary string can represent every integer in this range:

- `00000` represents 0.
- `01110` represents 14.
- `11111` represents 31.

Each binary string is a **chromosome**, and each bit is a **gene**. In the program, a chromosome is stored as a list of integers, for example `[0, 1, 1, 1, 0]`.

The fitness is the distance between $x^2$ and 200:

$$\text{fitness}(x)=|x^2-200|$$

Unlike the earlier exercises, **a smaller fitness value is better**, because the goal is to be as close to 200 as possible. A fitness of 0 would mean $x^2=200$ exactly.

| Chromosome | $x$ | $x^2$ | Fitness $\lvert x^2-200 \rvert$ |
|:----------:|----:|------:|--------------------------------:|
| `00000`    | 0   | 0     | 200                             |
| `01010`    | 10  | 100   | 100                             |
| `01110`    | 14  | 196   | 4                               |
| `01111`    | 15  | 225   | 25                              |

## 2. GA parameters

| Parameter         | Value  | Meaning                                  |
|-------------------|-------:|------------------------------------------|
| Population size   | 10     | Number of chromosomes in each generation |
| Chromosome length | 5 bits | Number of bits used to represent $x$     |
| Generations       | 64     | Number of evolutionary iterations        |
| Mutation rate     | 0.01   | Probability that each bit is flipped     |

## 3. Initial population

The program generates the initial population randomly: each of the 10 chromosomes has 5 genes, and each gene is randomly `0` or `1`.

## 4. Main steps of the Genetic Algorithm

### Step 1: Decode the chromosome

The binary chromosome is converted into a decimal integer. For example:

$$01110_2=14_{10}$$

The decoded value is then passed to the fitness function.

### Step 2: Evaluate fitness

For $x=14$:

$$|14^2-200|=|196-200|=4$$

The algorithm compares fitness values to identify the best chromosome, which is the one with the **smallest** value.

### Step 3: Selection --- Roulette Wheel Selection

Roulette selection gives a bigger chance to chromosomes with a bigger weight. Here a smaller distance is better, so the program uses the **inverse** of the fitness as the weight:

$$\text{weight}=\frac{1}{\text{fitness}}$$

For example, a chromosome with distance 4 gets weight $0.25$, while one with distance 100 gets weight $0.01$. The first one is 25 times more likely to be chosen as a parent. The program selects two parents for each mating operation.

Dividing by the fitness would fail if a distance were 0. This cannot happen here, because 200 is not a perfect square, so no integer $x$ gives exactly 0.

Selection samples from the old population and does not remove anything from it, so the same chromosome can be chosen as a parent more than once.

### Step 4: Crossover --- Single-point crossover

A random crossover point is selected between bit positions 1 and 4. The two parents exchange the portions after that point to produce two children.

For example, if the parents are:

- Parent 1: `101|10`
- Parent 2: `010|01`

After crossover:

- Child 1: `10101`
- Child 2: `01010`

The example illustrates the operation; the actual parents and crossover point are chosen randomly by the program.

### Step 5: Mutation --- Bit-flip mutation

Each bit in a child is independently checked against the mutation rate. If a bit is selected, it is flipped: `0` becomes `1` and `1` becomes `0`.

Mutation introduces variation into the population and can help the algorithm explore solutions that were not present among the parents.

### Step 6: Elitism

At the start of each generation, the current best chromosome (the one with the smallest distance) is copied directly into the new population. This prevents the best solution found so far from being lost through crossover or mutation.

### Step 7: Replace the population and report progress

The children are added to a separate list called the new population. It starts with the elite chromosome, and children are added two at a time until it has at least 10 chromosomes. Because 1 elite plus pairs of children gives an odd number, the program creates 11 and keeps the first 10.

The new population then **replaces the whole old population**. The parents are not kept unless they were copied by elitism.

The program prints the best chromosome of each generation with its decoded $x$ and its fitness. The algorithm repeats these steps for 64 generations.

**Important:** every part of the GA must agree on which direction is better. Here, **smaller** is better, so elitism and the final answer use `min`, and selection uses the inverse of the fitness as its weight.

## 5. Final result

After the last generation, the program finds the best chromosome in the final population and prints its binary representation, decimal value, and fitness.

The theoretical answer over the specified range is $x=14$:

$$14^2=196, \qquad |196-200|=4$$

The next closest value is $x=15$, with $15^2=225$ and a distance of 25, so $x=14$ is the best integer in the range.

| Item       | Value   |
|------------|--------:|
| Chromosome | `01110` |
| $x$        | 14      |
| Fitness    | 4       |

**Important:** A Genetic Algorithm is stochastic. The program may find a close value without finding the optimum in every run, because the initial population, parent selection, crossover points and mutation are all random.

## 6. How to run the exercise

Organize the files in these separate folders:

```text
Genetic Algorithm/
├── code/
│   └── closest_squared.py
└── explanation/
    └── closest_squared.md
```

To run the program, open a terminal in the `Genetic Algorithm` folder and execute:

```bash
python code/closest_squared.py
```

## 7. Points to remember

- A chromosome represents one possible value of $x$.
- A gene is one bit in the chromosome.
- Decoding converts a binary chromosome into the value of $x$.
- Fitness here is a **distance**, so smaller is better.
- Selection uses the inverse of the distance, so chromosomes closer to 200 are chosen more often.
- Crossover combines information from two parents.
- Mutation introduces random changes.
- Elitism keeps the best chromosome in the next generation.
- The new population replaces the old one completely.
