# Genetic Algorithm: Largest Rectangle with a Perimeter Limit

## Exercise

Use a Genetic Algorithm (GA) to find integer rectangle dimensions $x$ and $y$, each between 0 and 31, that maximize the area while keeping the perimeter at most 40:

$$
\text{maximize } xy, \qquad 0 \leq x,y \leq 31, \qquad 2(x+y) \leq 40
$$

The perimeter constraint simplifies to $x+y \leq 20$.

The Python implementation is stored separately at [`../code/largest_rectangle.py`](../code/largest_rectangle.py). This document explains the program; it intentionally does not reproduce the full source code.

## 1. Problem representation

Each chromosome has 10 bits. The first 5 bits represent $x$, and the last 5 bits represent $y$. Five bits can represent every integer from 0 to 31.

For example:

$$
\underbrace{01010}_{x=10}\;\underbrace{01010}_{y=10}
$$

The chromosome `0101001010` therefore represents a rectangle with width 10 and height 10.

The area is the fitness for valid rectangles. A rectangle that exceeds the perimeter limit receives fitness 0:

$$
\text{fitness}(x,y)=
\begin{cases}
xy, & x+y \leq 20 \\
0, & x+y > 20
\end{cases}
$$

| Chromosome | $x$ | $y$ | $x+y$ | Area | Fitness |
|:----------:|----:|----:|------:|-----:|--------:|
| `0101001010` | 10 | 10 | 20 | 100 | 100 |
| `0111100101` | 15 | 5 | 20 | 75 | 75 |
| `1111101111` | 31 | 31 | 62 | 961 | 0 (over the limit) |

The area of an invalid rectangle is not its fitness; the constraint makes its fitness 0.

## 2. GA parameters

| Parameter         | Value  | Meaning |
|-------------------|-------:|---------|
| Population size   | 50     | Number of chromosomes in each generation |
| Chromosome length | 10 bits | 5 bits for each dimension |
| Generations       | 50     | Number of evolutionary iterations |
| Mutation rate     | 0.05   | Probability that each bit is flipped |

## 3. Initial population

The program creates 50 random 10-bit chromosomes. Every chromosome decodes to a pair of integers from 0 to 31. Some initial rectangles may exceed the perimeter limit; they remain in the population but receive fitness 0.

## 4. Main steps of the Genetic Algorithm

### Step 1: Decode the chromosome

The first five bits are converted from binary to $x$, and the last five bits are converted to $y$. For example:

$$
01010_2=10_{10}, \qquad 01010_2=10_{10}
$$

### Step 2: Evaluate fitness

The program checks whether $x+y \leq 20$. If so, fitness is the area $xy$; otherwise, fitness is 0.

For $x=10$ and $y=10$, the rectangle is valid and has fitness $10 \times 10=100$. For $x=31$ and $y=31$, the constraint is violated, so fitness is 0.

### Step 3: Selection --- Roulette Wheel Selection

The program uses `random.choices()` to select two parents, assigning each chromosome a weight of `fitness + 1`.

A valid chromosome with a larger area is more likely to be selected. Adding 1 means that even a chromosome with fitness 0 has a small chance of selection, and the total selection weight is never zero.

Selection samples from the current population without removing parents, so the same chromosome can be chosen more than once.

### Step 4: Crossover --- Single-point crossover

A crossover point is chosen randomly between positions 1 and 9. The parents exchange the bits after that point to produce two children.

For example:

- Parent 1: `01010|01010`
- Parent 2: `01111|00101`

After crossover:

- Child 1: `0101000101`
- Child 2: `0111101010`

The split between $x$ and $y$ is not protected: crossover can happen within either 5-bit part or between them. The resulting 10-bit chromosomes still decode to values from 0 to 31.

### Step 5: Mutation --- Bit-flip mutation

Each bit in a child has a 5% chance of being flipped. A `0` changes to `1`, and a `1` changes to `0`. Mutation adds variation to the population.

### Step 6: Elitism and population replacement

At the start of each generation, the best chromosome in the current population is copied into the new population. This elite is protected from crossover and mutation for that generation.

The program then adds pairs of children until the new population has at least 50 chromosomes. Since it starts with one elite and adds two at a time, it can reach 51; the list is then trimmed to 50. The resulting population replaces the old one.

The program prints the best chromosome in the current population at the beginning of each generation. After all 50 iterations, it prints the best chromosome in the final population. Because children created during the last iteration are included in that final population, the final result may differ from the last generation-progress line.

## 5. Final result

The theoretical maximum is an area of 100, achieved by $x=y=10$. For a fixed sum no greater than 20, the product is greatest when the dimensions are as equal as possible; with integer dimensions and sum 20, that is 10 by 10.

| Chromosome | $x$ | $y$ | Perimeter | Area |
|:----------:|----:|----:|----------:|-----:|
| `0101001010` | 10 | 10 | 40 | 100 |

**Important:** A Genetic Algorithm is stochastic. The initial population, parent selection, crossover points, and mutations are random, so a run is not guaranteed to find the optimum.

The final output includes the chromosome, its decoded dimensions, and its fitness. The source currently labels the fitness line `fitnest`; this is just a printed label.

## 6. How to run the exercise

Organize the files in these separate folders:

```text
Genetic Algorithm/
├── code/
│   └── largest_rectangle.py
└── explanation/
    └── largest_rectangle.md
```

To run the program, open a terminal in the `Genetic Algorithm` folder and execute:

```bash
python code/largest_rectangle.py
```

## 7. Points to remember

- Each chromosome represents a pair of integer dimensions.
- The first 5 bits encode $x$; the last 5 bits encode $y$.
- Fitness is the area only when $x+y \leq 20$; invalid rectangles receive fitness 0.
- Selection favors larger valid areas, while `fitness + 1` keeps every chromosome selectable.
- Crossover and mutation may produce valid or invalid rectangles; fitness evaluation enforces the constraint.
- Elitism copies the current best chromosome into the next population.
- The next generation replaces the previous population.
