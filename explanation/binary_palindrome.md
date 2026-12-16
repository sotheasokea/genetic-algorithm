# Genetic Algorithm: Binary Palindrome

## Exercise

Use a Genetic Algorithm (GA) to find a 12-bit string that reads the same forwards and backwards and contains exactly 6 ones.

The Python implementation is stored separately at [`../code/binary_palindrome.py`](../code/binary_palindrome.py). This document explains the program; it does not reproduce the full source code.

## 1. Problem representation

Each chromosome is a 12-bit string. The first six bits must match the last six bits in reverse order. For example:

```text
First half:  011001
Second half: 100110
Chromosome:  011001100110
```

The second half is the reverse of the first, so this chromosome is a palindrome. Each half contains 3 ones, giving exactly 6 ones in total.

In any 12-bit palindrome, each half has the same number of ones. Therefore, to have exactly 6 ones overall, each half must contain exactly 3 ones.

## 2. Fitness

The fitness function combines palindrome matching with the number of ones:

- For each of the 6 mirrored pairs, matching bits add 1 point and differing bits subtract 1 point.
- In each half, up to 3 ones add points; each one above 3 subtracts a point.
- In the complete chromosome, up to 6 ones add points; each one above 6 subtracts a point.

The program chooses the chromosome with the **highest** fitness. A valid chromosome scores 18, the maximum possible:

| Chromosome | Palindrome? | Ones in halves | Total ones | Fitness |
|:----------:|:-----------:|:--------------:|-----------:|--------:|
| `011001100110` | Yes | 3 and 3 | 6 | 18 |
| `111100001111` | Yes | 4 and 4 | 8 | 2 |
| `000000000000` | Yes | 0 and 0 | 0 | 6 |
| `011001100101` | No | 3 and 3 | 6 | 14 |
| `111100001110` | No | 4 and 3 | 7 | 5 |

This shows why both requirements matter: a palindrome with the wrong number of ones, or a six-one string that is not a palindrome, is not a valid solution.

A 12-bit palindrome always has an even number of ones because every bit has a mirrored partner. Therefore, a string with 7 ones cannot be a palindrome and does not satisfy this exercise.

## 3. GA parameters

| Parameter | Value | Meaning |
|-----------|------:|---------|
| Population size | 50 | Chromosomes in each generation |
| Chromosome length | 12 bits | Number of bits in each chromosome |
| Generations | 200 | Number of evolutionary iterations |
| Mutation rate | 0.05 | Probability that each bit is flipped |

## 4. Main steps of the Genetic Algorithm

### Step 1: Create the initial population

The program generates 50 random chromosomes. Each chromosome contains 12 randomly chosen `0` and `1` bits.

### Step 2: Evaluate fitness

The fitness function compares each bit in the first half with the corresponding mirrored bit in the second half. It also scores the number of ones in each half and in the whole chromosome.

For `011001100110`, all mirrored pairs match, each half has 3 ones, and the total is 6 ones. Its fitness is 18.

### Step 3: Selection --- Roulette Wheel Selection

The fitness function can return negative scores, but roulette-wheel selection needs non-negative weights. The program shifts every score using:

$$
\text{weight}=\text{fitness}-\text{lowest fitness}+1
$$

This makes the lowest weight exactly 1 and keeps all other weights positive, even when the original fitness scores are negative. For example, scores of $-3$, $0$, and $4$ become weights of $1$, $4$, and $8$. Higher-fitness chromosomes therefore remain more likely to be selected. The program selects two parents, and the same chromosome may be chosen more than once.

### Step 4: Crossover --- Single-point crossover

A random split point is selected between bit positions 1 and 11. The parents exchange the parts after that point to produce two children. Crossover can break the palindrome pattern, so each child is evaluated by the fitness function in the next generation.

### Step 5: Mutation --- Bit-flip mutation

Each bit in a child has a 5% chance of being flipped:

- `0` becomes `1`.
- `1` becomes `0`.

Mutation introduces variation into the population.

### Step 6: Elitism

The best chromosome in the current population is copied unchanged into the next population. This prevents the best chromosome found so far from being lost through crossover or mutation.

### Step 7: Replace the population and report progress

The new population starts with the elite chromosome. Children are added two at a time until the population reaches at least 50 chromosomes, then it is truncated to exactly 50. The new population replaces the old one.

The program prints the best chromosome and its fitness in each generation.

## 5. Final result

After the final generation, the program prints the best chromosome and displays its two halves. It then checks whether the complete chromosome is a palindrome.

For example:

```text
chromosome: 011001100110
011001  100110
Binary Palindrome
```

The two halves each contain 3 ones, so this example has exactly 6 ones and satisfies both exercise requirements.

**Note:** The final output checks palindrome symmetry. To confirm the count requirement from the displayed halves, count the ones in each half and verify that the total is 6. A GA is stochastic, so a run may not find the maximum-fitness solution every time.

## 6. How to run the exercise

Organize the files in these separate folders:

```text
Genetic Algorithm/
├── code/
│   └── binary_palindrome.py
└── explanation/
    └── binary_palindrome.md
```

To run the program, open a terminal in the `Genetic Algorithm` folder and execute:

```bash
python code/binary_palindrome.py
```

## 7. Points to remember

- Each chromosome is a 12-bit string.
- The six mirrored pairs must match for the chromosome to be a palindrome.
- A valid solution must also contain exactly 6 ones.
- In a valid 12-bit palindrome, each half contains 3 ones.
- The fitness function rewards matching pairs and the target count.
- A valid solution has the maximum fitness of 18.
- The GA is stochastic, so results can vary between runs.
