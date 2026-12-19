# Genetic Algorithm: Maximizing $f(x)=x\sin(x)$

## Exercise

Implement a Genetic Algorithm (GA) in Python to find the maximum value
of:

$$f(x)=x\sin(x), \qquad 0 \leq x \leq 20$$

The Python implementation is stored separately at
[../code/real_value_max.py](../code/real_value_max.py). This document
explains the program; it intentionally does not reproduce the full source
code.

## 1. Problem representation

The program uses a 10-bit binary chromosome. The first five bits are
converted to an integer, and the last five bits are converted to a decimal
fraction:

```text
chromosome = first 5 bits + last 5 bits
```

For example, `0111010101` is decoded as:

```text
01110_2 = 14
0101_2  = 5
14.5
```

The program therefore uses a custom decimal-style encoding rather than a
standard uniform mapping from all 10-bit strings to `[0, 20]`.

The objective function is:

$$f(x)=x\sin(x)$$

Because the goal is to maximize the function, a larger objective value is
better.

## 2. GA parameters

| Parameter         | Value   | Meaning                                  |
|-------------------|--------:|------------------------------------------|
| Population size   | 50      | Number of chromosomes in each generation |
| Chromosome length | 10 bits | Number of bits in one chromosome         |
| Generations       | 100     | Number of evolutionary iterations        |
| Mutation rate     | 0.1     | Probability that each bit is flipped     |

The mutation rate of 0.1 means that each bit has a 10% chance of changing
from `0` to `1` or from `1` to `0` whenever mutation is applied.

## 3. Initial population

The program generates 50 random chromosomes. Each chromosome contains 10
random bits, where each bit is either `0` or `1`.

## 4. Main steps of the Genetic Algorithm

### Step 1: Decode the chromosome

The first five bits are converted to an integer. The last five bits are
converted to an integer and placed after a decimal point.

For example:

$$01110_2=14_{10}, \qquad 0101_2=5_{10}$$

The chromosome `0111010101` therefore decodes to `14.5`.

Because this encoding can produce values greater than 20, the fitness
function checks for values outside the allowed domain.

### Step 2: Evaluate fitness

The program calculates:

$$f(x)=x\sin(x)$$

For `x = 14.5`:

$$f(14.5)=14.5\sin(14.5)\approx 13.556$$

The program compares fitness values to identify the best chromosome in the
population.

### Step 3: Selection --- Roulette Wheel Selection

The program uses `random.choices()` to select two parents. It first
calculates all fitness values, finds their minimum, and then uses:

$$\text{weight}=\text{fitness}-\text{minimum}+1$$

A chromosome with a larger weight has a greater probability of being
selected. This shift makes the weights positive while preserving the
relative ranking of the fitness values.

### Step 4: Crossover --- Single-point crossover

A random crossover point is selected between bit positions 1 and 9. The
two parents exchange the portions after that point to produce two children.

For example:

- Parent 1: `01110|10101`
- Parent 2: `10011|01010`

After crossover:

- Child 1: `0111001010`
- Child 2: `1001110101`

The example illustrates the operation; the actual parents and crossover
point are chosen randomly by the program.

### Step 5: Mutation --- Bit-flip mutation

Each bit in a child is independently checked against the mutation rate.
If a bit is selected, it is flipped:

- `0` changes to `1`.
- `1` changes to `0`.

Mutation introduces variation and can help the algorithm explore solutions
that were not present among the parents.

### Step 6: Elitism

At the start of each generation, the current best chromosome is copied
directly into the new population. This prevents the best solution found so
far from being lost through crossover or mutation.

### Step 7: Replace the population and report progress

The program starts the new population with the elite chromosome and adds
children in pairs until it has at least 50 chromosomes. It then keeps the
first 50 chromosomes. The new population replaces the old population. The
program then prints the best chromosome, decoded value, and fitness for
that generation.

The algorithm repeats these steps for 100 generations.

## 5. Final result

After the generation loop finishes, the program finds the best chromosome in
the final population and prints:

- the chromosome,
- its decoded value,
- $f(x)=x\sin(x)$,
- its fitness.

The program prints the best chromosome from each generation before it
creates the next population. The final result is the best chromosome in
the population after the last generation.

For the current 10-bit encoding and fitness function, the exact best
candidate is:

| Item            | Value                  |
|-----------------|-----------------------:|
| Chromosome      | `1010000000`           |
| $x$             | 20.0                   |
| $f(x)=x\sin(x)$ | 18.258905014552553     |
| Fitness         | 18.258905014552553     |

The first five bits decode to 20 and the last five bits decode to 0:

$$10100_2=20_{10}, \qquad 00000_2=0_{10}$$

Therefore:

$$x=20.0, \qquad f(20)=20\sin(20)\approx 18.258905$$

An exact check of all 1024 chromosomes using the current `decode()` and
`fitness()` rules shows that this is the maximum valid candidate.

The algorithm is stochastic, so the final chromosome may change between
runs because the initial population, parent selection, crossover points,
and mutation are random.

## 6. How to run the exercise

Organize the files in these separate folders:

```text
Genetic Algorithm/
├── code/
│   └── real_value_max.py
└── explanation/
    └── real_value_max.md
```

To run the program, open a terminal in the `Genetic Algorithm` folder and
execute:

```bash
python code/real_value_max.py
```

## 7. Points to remember

- A chromosome represents one possible value of $x$.
- The program uses a custom 5-bit integer plus 5-bit decimal encoding.
- `fitness()` returns `0` for `x > 20`; otherwise it returns
  $x\sin(x)$, including negative objective values.
- Selection shifts the fitness values by the population minimum and adds
  1 before passing them to `random.choices()`.
- Crossover combines information from two parents.
- Mutation introduces random changes.
- Elitism keeps the best chromosome in the next generation.
- The new population replaces the old one completely.
