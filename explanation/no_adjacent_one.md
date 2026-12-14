# Genetic Algorithm: Maximum Ones Without Adjacent Ones

## Exercise

Implement a Genetic Algorithm (GA) in Python to evolve a 12-bit string with as many `1`s as possible, while ensuring that no two `1`s are next to each other.

The Python implementation is stored separately at [`../code/no_adjacent_one.py`](../code/no_adjacent_one.py). This document explains the program; it intentionally does not reproduce the full source code.

## 1. Problem representation

Each possible solution is a 12-bit chromosome, stored as a string of `0` and `1` characters. Each bit is a **gene**. For example:

```text
101010101010
```

The program does not decode the chromosome into a number. Instead, it counts:

- $n$: the total number of `1`s.
- $k$: the number of neighboring pairs of `1`s.

The fitness function first calculates a score and then turns it into a cost:

$$\text{score}=n-2k$$

$$\text{fitness}=6-\text{score}$$

The maximum possible number of non-adjacent `1`s in a 12-bit string is 6. A smaller fitness is better, so fitness 0 represents an optimal string: six `1`s with no adjacent pair.

The loop that counts adjacent pairs checks each neighboring position. For example, `111` contains two adjacent pairs: the first and second bits, and the second and third bits.

| Chromosome       | Number of `1`s ($n$) | Adjacent pairs ($k$) | Score | Fitness |
|:----------------:|---------------------:|---------------------:|------:|--------:|
| `101010101010`   | 6 | 0  | 6   | 0  |
| `101010101011`   | 7 | 1  | 5   | 1  |
| `111111111111`   | 12 | 11 | -10 | 16 |

This shows how the function balances the two goals: adding `1`s increases the score, while each adjacent pair reduces it by 2.

## 2. GA parameters

| Parameter         | Value  | Meaning                                      |
|-------------------|-------:|----------------------------------------------|
| Population size   | 10     | Number of chromosomes in each generation     |
| Chromosome length | 12 bits| Number of genes in each chromosome           |
| Generations       | 100    | Number of evolutionary iterations            |
| Mutation rate     | 0.1    | Probability that each bit is flipped         |

## 3. Initial population

The program generates the initial population randomly. Each of the 10 chromosomes contains 12 randomly chosen `0` and `1` characters.

## 4. Main steps of the Genetic Algorithm

### Step 1: Evaluate fitness

For each chromosome, the program counts its `1`s and its adjacent `11` pairs, then calculates its fitness. The GA uses `min` to find the best chromosome, so a lower fitness value is better.

For `101010101011`, there are 7 ones and 1 adjacent pair:

$$\text{score}=7-2(1)=5,\qquad \text{fitness}=6-5=1$$

### Step 2: Selection --- Roulette Wheel Selection

The program uses the inverse of fitness plus 1 as each chromosome's selection weight:

$$\text{weight}=\frac{1}{\text{fitness}+1}$$

A lower fitness produces a higher weight, making that chromosome more likely to be selected as a parent. Adding 1 ensures that even a chromosome with fitness 0 has a valid weight. Two parents are selected for each mating operation, and the same chromosome can be chosen more than once.

### Step 3: Crossover --- Single-point crossover

A random crossover point is selected between bit positions 1 and 11. The parents exchange the parts after that point to produce two children.

For example, with the crossover point after the fourth bit:

- Parent 1: `1010|10101010`
- Parent 2: `0101|01010101`
- Child 1: `101001010101`
- Child 2: `010110101010`

The example illustrates the operation; the actual parents and crossover point are chosen randomly by the program.

### Step 4: Mutation --- Bit-flip mutation

Each bit in a child is independently checked against the mutation rate. If selected, the bit is flipped: `0` becomes `1`, and `1` becomes `0`.

With a mutation rate of 0.1, each bit has a 10% chance of changing. Mutation introduces variation and can help the population explore new strings.

### Step 5: Elitism

At the start of each generation, the current best chromosome is copied directly into the new population. This prevents the best chromosome from being lost through crossover or mutation.

### Step 6: Replace the population and report progress

The new population starts with the elite chromosome. Children are added two at a time until the population contains at least 10 chromosomes. This creates 11, so the program keeps the first 10.

The new population then **replaces the whole old population**. The parents are not kept unless one is copied as the elite. The program prints the best chromosome and its fitness for each generation.

The program always runs all 100 generations; it does not stop early when fitness reaches 0. However, once an optimal chromosome is the best in a generation, elitism carries it forward.

## 5. Final result

There are seven optimal 12-bit strings with six `1`s and no two adjacent:

```text
010101010101
100101010101
101001010101
101010010101
101010100101
101010101001
101010101010
```

Each has fitness 0. The Genetic Algorithm prints one best chromosome from its final population; it does not enumerate all seven solutions. Because the initial population, parent selection, crossover points and mutations are random, a run is not guaranteed to find an optimal string within 100 generations.

## 6. How to run the exercise

Organize the files in these separate folders:

```text
Genetic Algorithm/
├── code/
│   └── no_adjacent_one.py
└── explanation/
    └── no_adjacent_one.md
```

To run the program, open a terminal in the `Genetic Algorithm` folder and execute:

```bash
python code/no_adjacent_one.py
```

## 7. Points to remember

- A chromosome is a string of 12 bits.
- The fitness function rewards more `1`s and penalizes adjacent pairs.
- A fitness of 0 means the string has six `1`s and no two are adjacent.
- Lower fitness is better, so selection uses the inverse of fitness plus 1 as its weight.
- Crossover combines parts of two parent chromosomes.
- Mutation introduces random changes to individual bits.
- Elitism carries the best chromosome into the next generation.
- The population is replaced each generation, and the program runs all 100 generations.
