# Genetic Algorithm: Roots of a Quadratic Equation

## Exercise

Implement a Genetic Algorithm (GA) in Python to find integer values of $x$ between 0 and 31 that solve the equation:

$$x^2-9x+20=0, \qquad 0 \leq x \leq 31$$

The Python implementation is stored separately at [`../code/quadratic_equation_roots.py`](../code/quadratic_equation_roots.py). This document explains the program; it intentionally does not reproduce the full source code.

## 1. Problem representation

The search range contains the integers from 0 to 31. A 5-bit binary string can represent every integer in this range:

- `00000` represents 0.
- `00100` represents 4.
- `00101` represents 5.
- `11111` represents 31.

Each binary string is a **chromosome**, and each bit is a **gene**. In the program, a chromosome is stored as a string of `0` and `1` characters, for example `'00101'`.

A value of $x$ is a solution when the left side of the equation equals 0. To measure how close a chromosome is to a solution, the fitness is the absolute value of the left side:

$$\text{fitness}(x)=|x^2-9x+20|$$

A **smaller** fitness value is better, and a fitness of 0 means $x$ is an exact solution.

| Chromosome | $x$ | $x^2-9x+20$ | Fitness |
|:----------:|----:|------------:|--------:|
| `00000`    | 0   | 20          | 20      |
| `00100`    | 4   | 0           | 0       |
| `00101`    | 5   | 0           | 0       |
| `00110`    | 6   | 2           | 2       |
| `01010`    | 10  | 30          | 30      |
| `11111`    | 31  | 702         | 702     |

## 2. GA parameters

| Parameter         | Value  | Meaning                                  |
|-------------------|-------:|------------------------------------------|
| Population size   | 10     | Number of chromosomes in each generation |
| Chromosome length | 5 bits | Number of bits used to represent $x$     |
| Generations       | 20     | Number of evolutionary iterations        |
| Mutation rate     | 0.01   | Probability that each bit is flipped     |

## 3. Initial population

The program generates the initial population randomly: each of the 10 chromosomes is a string of 5 randomly chosen `0` and `1` characters.

## 4. Main steps of the Genetic Algorithm

### Step 1: Decode the chromosome

The binary string is converted into a decimal integer. For example:

$$00101_2=5_{10}$$

The decoded value is then passed to the fitness function.

### Step 2: Evaluate fitness

For $x=6$:

$$|6^2-9(6)+20|=|36-54+20|=2$$

The algorithm compares fitness values to identify the best chromosome, which is the one with the **smallest** value.

### Step 3: Selection --- Roulette Wheel Selection

Roulette selection gives a bigger chance to chromosomes with a bigger weight. Here a smaller fitness is better, so the program uses the inverse of the fitness plus 1 as the weight:

$$\text{weight}=\frac{1}{\text{fitness}+1}$$

For example, a solution with fitness 0 gets weight 1, while a chromosome with fitness 4 gets weight $0.2$. The program selects two parents for each mating operation.

The $+1$ is needed because this equation has solutions with fitness exactly 0. Without it the program would divide by zero.

Selection samples from the old population and does not remove anything from it, so the same chromosome can be chosen as a parent more than once.

### Step 4: Crossover --- Single-point crossover

A random crossover point is selected between bit positions 1 and 4. The two parents exchange the portions after that point to produce two children.

For example, if the parents are:

- Parent 1: `001|00`
- Parent 2: `110|01`

After crossover:

- Child 1: `00101`
- Child 2: `11000`

Here Child 1 is `00101`, which is the root $x=5$. The example illustrates the operation; the actual parents and crossover point are chosen randomly by the program.

### Step 5: Mutation --- Bit-flip mutation

Each bit in a child is independently checked against the mutation rate. If a bit is selected, it is flipped: `0` becomes `1` and `1` becomes `0`.

Mutation introduces variation into the population and can help the algorithm explore solutions that were not present among the parents.

### Step 6: Elitism

At the start of each generation, the current best chromosome (the one with the smallest fitness) is copied directly into the new population. This prevents the best solution found so far from being lost through crossover or mutation.

### Step 7: Replace the population and report progress

The children are added to a separate list called the new population. It starts with the elite chromosome, and children are added two at a time until it has at least 10 chromosomes. Because 1 elite plus pairs of children gives an odd number, the program creates 11 and keeps the first 10.

The new population then **replaces the whole old population**. The parents are not kept unless they were copied by elitism.

The program prints the best chromosome of each generation with its decoded $x$ and its fitness. The algorithm repeats these steps for 20 generations.

**Important:** every part of the GA must agree on which direction is better. Here, **smaller** is better, so elitism and the final answer use `min`, and selection gives larger weights to smaller fitness values.

## 5. Final result

After the last generation, the program finds the best chromosome in the final population and prints its binary representation, decimal value, and fitness.

The equation can be factored:

$$x^2-9x+20=(x-4)(x-5)=0$$

So there are two solutions in the range:

| Chromosome | $x$ | Fitness |
|:----------:|----:|--------:|
| `00100`    | 4   | 0       |
| `00101`    | 5   | 0       |

A run is successful if it ends with a fitness of 0, which means either root is accepted. Different runs may end with different roots.

**Important:** A Genetic Algorithm is stochastic. The program may end close to a root without reaching it in every run, because the initial population, parent selection, crossover points and mutation are all random.

## 6. How to run the exercise

Organize the files in these separate folders:

```text
Genetic Algorithm/
├── code/
│   └── quadratic_equation_roots.py
└── explanation/
    └── quadratic_equation_roots.md
```

To run the program, open a terminal in the `Genetic Algorithm` folder and execute:

```bash
python code/quadratic_equation_roots.py
```

## 7. Points to remember

- A chromosome represents one possible value of $x$.
- A gene is one bit in the chromosome.
- Fitness is the distance of the equation's left side from 0, so smaller is better.
- A fitness of 0 means $x$ is an exact root.
- Selection uses $1/(\text{fitness}+1)$ as the weight, so it never divides by zero.
- Crossover combines information from two parents.
- Mutation introduces random changes.
- Elitism keeps the best chromosome in the next generation.
- The new population replaces the old one completely.
- The problem has more than one correct answer.
