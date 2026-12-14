# Genetic Algorithm: Pythagorean Triple

## Exercise

Implement a Genetic Algorithm (GA) in Python to find positive integers $a$, $b$ and $c$ between 1 and 31 that satisfy the Pythagorean equation:

$$a^2+b^2=c^2, \qquad 1 \leq a,b,c \leq 31$$

The Python implementation is stored separately at [`../code/pythagorean_triple.py`](../code/pythagorean_triple.py). This document explains the program; it intentionally does not reproduce the full source code.

## 1. Problem representation

The program represents three integers with one 15-bit chromosome. Each integer uses 5 bits, so the chromosome is divided into three consecutive sections:

| Bits       | Represents |
|------------|------------|
| 1–5        | $a$        |
| 6–10       | $b$        |
| 11–15      | $c$        |

Each section can represent a value from 0 to 31. For example, the chromosome `000110010000101` is divided into `00011`, `00100` and `00101`, which decode to $(a,b,c)=(3,4,5)$.

The code can therefore decode zero, even though the exercise asks for positive integers. Its fitness function assigns a large penalty to any chromosome where a value is zero or where $c$ is smaller than either $a$ or $b$.

For valid candidates, the fitness is the absolute difference between the two sides of the equation:

$$\text{fitness}(a,b,c)=|a^2+b^2-c^2|$$

A **smaller** fitness is better, and a fitness of 0 means the values form an exact Pythagorean triple.

| Chromosome      | $(a,b,c)$ | $a^2+b^2-c^2$ | Fitness |
|:---------------:|:---------:|--------------:|--------:|
| `000110010000101` | $(3,4,5)$ | $9+16-25=0$ | 0 |
| `001000000010100` | $(4,0,20)$ | — | 1,000,000 (penalty) |
| `001010110000110` | $(5,12,6)$ | — | 1,000,000 (penalty) |
| `001010110000101` | $(5,12,5)$ | $25+144-25=144$ | 144 |

The penalty value is used instead of the equation distance when a candidate contains zero or violates the requirement that $c$ be at least as large as both $a$ and $b$.

## 2. GA parameters

| Parameter         | Value  | Meaning                                        |
|-------------------|-------:|------------------------------------------------|
| Population size   | 30     | Number of chromosomes in each generation       |
| Chromosome length | 15 bits| Five bits each for $a$, $b$ and $c$            |
| Generations       | 300    | Maximum number of evolutionary iterations      |
| Mutation rate     | 0.2    | Probability that each bit is flipped           |

## 3. Initial population

The program generates the initial population randomly. Each of the 30 chromosomes is a string of 15 randomly chosen `0` and `1` characters. The strings are then decoded into three integers when their fitness is evaluated.

## 4. Main steps of the Genetic Algorithm

### Step 1: Decode the chromosome

The chromosome is split into three 5-bit sections, and each section is converted from binary to decimal. For example:

$$\texttt{00011}=3,\qquad \texttt{00100}=4,\qquad \texttt{00101}=5$$

This gives $(a,b,c)=(3,4,5)$.

### Step 2: Evaluate fitness

For a valid candidate such as $(3,4,5)$:

$$|3^2+4^2-5^2|=|9+16-25|=0$$

The algorithm compares fitness values to identify the best chromosome, which is the one with the **smallest** value. Candidates with a zero value or with $c<a$ or $c<b$ receive a fitness of $10^6$ instead of the equation distance.

### Step 3: Selection --- Roulette Wheel Selection

Roulette selection gives a bigger chance to chromosomes with a bigger weight. Since a smaller fitness is better, the program uses the inverse of fitness plus 1 as the weight:

$$\text{weight}=\frac{1}{1+\text{fitness}}$$

For example, a chromosome with fitness 0 gets weight 1, while one with fitness 9 gets weight 0.1. A penalized chromosome gets a very small weight. Adding 1 means the program can calculate a weight even when fitness is 0.

The program selects two parents for each mating operation. Selection samples from the current population without removing chromosomes, so the same chromosome can be chosen more than once.

### Step 4: Crossover --- Single-point crossover

A random crossover point is selected between bit positions 1 and 14. The parents exchange the portions after that point to produce two children.

For example, if the parents are:

- Parent 1: `0001100|10000101`
- Parent 2: `0010100|11001100`

After crossover:

- Child 1: `000110011001100`
- Child 2: `001010010000101`

The crossover can happen anywhere in the 15-bit string, including inside one of the 5-bit sections. The example illustrates the operation; the actual parents and crossover point are chosen randomly by the program.

### Step 5: Mutation --- Bit-flip mutation

Each bit in a child is independently checked against the mutation rate. If selected, the bit is flipped: `0` becomes `1` and `1` becomes `0`.

With a mutation rate of 0.2, each bit has a 20% chance of changing. Mutation introduces variation and can help the algorithm explore candidates not present among the parents.

For this exercise, lower mutation rates were tried but did not work as well; the higher rate helped the program find an exact triple faster in the observed runs. This is an experimental observation, not a guarantee: results vary between runs, and too much mutation can also disrupt useful chromosomes. For future work, experiment with a range of mutation rates, compare results across multiple runs, and determine which rate works best for this problem.

### Step 6: Elitism

At the start of each generation, the current best chromosome (the one with the smallest fitness) is copied directly into the new population. This prevents the best candidate in that generation from being lost through crossover or mutation.

### Step 7: Replace the population and report progress

The new population starts with the elite chromosome. Children are added two at a time until it contains at least 30 chromosomes. Since one elite plus pairs of children gives an odd total, the program may create 31 and then keep the first 30.

The new population **replaces the whole old population**. The parents are not kept unless one is copied as the elite. The program prints the best chromosome's decoded values and fitness for each generation. If the best fitness reaches 0, the loop stops early; otherwise, it runs for up to 300 generations.

**Important:** every part of the GA must agree on which direction is better. Here, **smaller** is better, so the best chromosome is found with `min`, and selection uses a larger weight for smaller fitness values.

## 5. Final result

After the loop, the program finds and prints the best chromosome in the final population, its decoded $(a,b,c)$ values and its fitness.

One exact solution in the search range is $(3,4,5)$:

$$3^2+4^2=9+16=25=5^2$$

Other triples in the range are possible too, including $(5,12,13)$ and $(8,15,17)$. The program does not require $a \leq b$, so swapping the two legs of a triple is also valid.

There are many valid answers, but this program searches for one, not all of them. It stops early when the best chromosome in a generation has fitness 0, so the printed answer is the first exact triple it finds.

**Important:** A Genetic Algorithm is stochastic. The initial population, parent selection, crossover points and mutations are random, so a run may not find an exact triple. A fitness of 0 indicates success; a nonzero fitness means the best candidate found is not an exact solution.

## 6. How to run the exercise

Organize the files in these separate folders:

```text
Genetic Algorithm/
├── code/
│   └── pythagorean_triple.py
└── explanation/
    └── pythagorean_triple.md
```

To run the program, open a terminal in the `Genetic Algorithm` folder and execute:

```bash
python code/pythagorean_triple.py
```

## 7. Points to remember

- One chromosome encodes three values using three consecutive 5-bit sections.
- Each value can be decoded from 0 to 31, but zero is penalized because the exercise requires positive integers.
- Fitness measures how far $a^2+b^2$ is from $c^2$, so smaller is better.
- A fitness of 0 means the candidate is an exact Pythagorean triple.
- Candidates with zero values or with $c$ smaller than either leg receive a large penalty.
- Selection favors chromosomes with smaller fitness.
- Crossover combines parts of two parent chromosomes.
- Mutation introduces random changes to individual bits.
- Elitism carries the best chromosome into the next generation.
- The new population replaces the old one completely.
