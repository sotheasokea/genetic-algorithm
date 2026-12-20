# Genetic Algorithm: Evolve a Sorted List

## Exercise

Implement a Genetic Algorithm (GA) to evolve a list of 10 digits from 0 to 9 in which each digit is larger than the one before it.

The Python implementation is stored separately at [../code/evolve_sorted_list.py](../code/evolve_sorted_list.py). This document explains the current implementation; it does not reproduce the full source code.

## 1. Problem representation

Each chromosome is a 40-bit binary string. It contains 10 genes, and each gene is a 4-bit binary number:

```text
Chromosome: 0000 0001 0010 0011 0100 0101 0110 0111 1000 1001
Decoded list: 0, 1, 2, 3, 4, 5, 6, 7, 8, 9
```

Each 4-bit gene can represent an integer from 0 to 15. The exercise asks for digits from 0 to 9, so genes from 10 to 15 are invalid and receive a fitness penalty.

The chromosome is decoded from left to right. Every four bits are converted to one decimal integer.

## 2. GA parameters

| Parameter | Value | Meaning |
|-----------|------:|---------|
| Population size | 100 | Chromosomes in each generation |
| Chromosome length | 40 bits | Ten 4-bit genes |
| Generations | 5000 | Number of evolutionary iterations |
| Mutation rate | 0.05 | Probability that each bit is flipped |
| Tournament size | 5 | Chromosomes sampled for each tournament |

## 3. Current fitness function

The current implementation uses a running maximum:

1. Start with the first decoded number as `max`.
2. For each later number:
   - Add 1 if the number is greater than `max`.
   - Otherwise, subtract 1.
   - If the number is greater than `max`, update `max` to that number.
3. For every decoded number greater than 9, subtract that number from the score.

This is a **maximization** fitness: a larger score is better.

For example, consider:

```text
[1, 3, 2, 3, 0, 0, 0, 0, 0, 0]
```

The running maximum produces:

| Current number | Running maximum before comparison | Result | Score change |
|---------------:|----------------------------------:|--------|-------------:|
| 3 | 1 | New maximum | +1 |
| 2 | 3 | Not a new maximum | -1 |
| 3 | 3 | Not a new maximum | -1 |
| 0 | 3 | Not a new maximum | -1 |
| 0 | 3 | Not a new maximum | -1 |
| 0 | 3 | Not a new maximum | -1 |
| 0 | 3 | Not a new maximum | -1 |
| 0 | 3 | Not a new maximum | -1 |
| 0 | 3 | Not a new maximum | -1 |

The final fitness is:

$$1-1-1-1-1-1-1-1-1=-7$$

The strictly increasing list:

```text
[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
```

has nine new records, so its fitness is 9.

The invalid-digit penalty is applied separately. For example, a list ending in 10 receives a 10-point penalty for that invalid digit.

### Important difference from the exercise statement

The exercise description says that fitness is the number of adjacent pairs that are in increasing order. The current fitness uses the running maximum instead.

For example:

```text
[1, 3, 2, 3]
```

has two adjacent increasing pairs:

```text
1 < 3
2 < 3
```

The current running-maximum fitness gives a score of -1 because:

```text
3 > 1 -> +1
2 <= 3 -> -1
3 <= 3 -> -1
```

The three score changes total:

$$+1-1-1=-1$$

Therefore, the current code does not implement the exact adjacent-pair fitness stated in the exercise. This document explains the old implementation without changing it.

## 4. Main steps of the Genetic Algorithm

### Step 1: Create the initial population

The program creates 100 random 40-bit chromosomes. Each bit is independently chosen as `0` or `1`.

The random population usually contains many invalid digits and many lists that are not increasing.

### Step 2: Decode and evaluate fitness

Each chromosome is divided into ten 4-bit groups. Each group is converted from binary to a decimal integer.

The decoded list is passed to the fitness function. The program uses `max()` to select the chromosome with the highest fitness in the current population.

### Step 3: Selection --- Tournament selection

For each parent, the program:

1. Randomly samples five chromosome indices.
2. Calculates the fitness of each sampled chromosome.
3. Returns the chromosome with the highest fitness.

The same chromosome can be selected more than once as a parent.

The file also contains a roulette-wheel selection function, but the main algorithm currently leaves it commented out and uses tournament selection.

### Step 4: Crossover --- Single-point crossover

The program chooses a random crossover point between gene boundaries:

```text
Parent 1: 0000 0001 0010 | 0011 0100 0101 0110 0111 1000 1001
Parent 2: 1001 1000 0111 | 0110 0101 0100 0011 0010 0001 0000
```

The two parents exchange the portions after the selected point to produce two children. The crossover point is always a multiple of four bits, so it does not split a 4-bit gene.

### Step 5: Mutation --- Bit-flip mutation

Each bit in a child has a 5% chance of being flipped:

- `0` becomes `1`.
- `1` becomes `0`.

Mutation introduces variation into the population.

### Step 6: Elitism

The best chromosome in the current population is copied directly into the new population.

This prevents the best chromosome found so far from being lost through crossover or mutation.

### Step 7: Replace the population and report progress

The new population begins with the elite chromosome. Parent selection, crossover, and mutation add children two at a time until the population reaches 100 chromosomes.

The program prints the best decoded list and its fitness for every generation.

## 5. Final result

After 5000 generations, the program selects the chromosome with the highest fitness in the final population and prints its decoded list and fitness.

For the current running-maximum fitness, a valid strictly increasing list of ten digits is:

```text
[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
```

Its current fitness is 9.

The GA is stochastic, so different runs can produce different final lists and fitness values. The current implementation does not guarantee that every run reaches the target list.

## 6. How to run the exercise

Organize the files in these separate folders:

```text
Genetic Algorithm/
├── code/
│   └── evolve_sorted_list.py
└── explanation/
    └── evolve_sorted_list.md
```

To run the program, open a terminal in the `Genetic Algorithm` folder and execute:

```bash
python code/evolve_sorted_list.py
```

## 7. Points to remember

- Each chromosome contains ten 4-bit genes.
- The program decodes every four bits into one integer.
- The current fitness uses a running maximum, not an adjacent-pair count.
- A number greater than the running maximum adds 1 point and updates the maximum.
- A number not greater than the running maximum subtracts 1 point.
- Every decoded number greater than 9 subtracts its value as a penalty.
- Tournament selection chooses the best of five random chromosomes.
- Crossover selects a gene-boundary split point.
- Mutation flips each bit with a 5% probability.
- Elitism preserves the current best chromosome.
- The current implementation's fitness does not exactly match the exercise's stated adjacent-pair fitness.
