# Genetic Algorithm: OneMax and ZeroMax

## Exercise

Implement a Genetic Algorithm (GA) in Python to solve two very similar problems:

- **OneMax:** evolve a 20-bit string that contains as many `1`s as possible.
- **ZeroMax:** evolve a 20-bit string that contains as many `0`s as possible.

The two programs use the same approach. The only difference is what the fitness function counts.

The Python implementations are stored separately at [../code/one_max.py](../code/one_max.py) and [../code/zero_max.py](../code/zero_max.py). This document explains both programs; it intentionally does not reproduce the full source code.

## 1. Problem representation

Each solution is a 20-bit chromosome, stored as a list of integers, for example:

```text
[1, 0, 1, 1, 0, 0, 1, 0, 1, 1, 0, 1, 0, 0, 1, 1, 1, 0, 0, 1]
```

Each bit is a **gene**. The chromosome is not decoded into a number to calculate fitness; the fitness only counts bits.

The fitness functions are:

| Problem | Fitness                  | Best possible chromosome   | Best fitness |
|---------|--------------------------|:--------------------------:|-------------:|
| OneMax  | number of `1`s           | `11111111111111111111`     | 20           |
| ZeroMax | number of `0`s           | `00000000000000000000`     | 20           |

For both problems a larger fitness value means a better chromosome, so the GA always **maximizes** fitness.

For example, the chromosome `10110010` has four `1`s and four `0`s, so it has fitness 4 for OneMax and fitness 4 for ZeroMax.

## 2. GA parameters

| Parameter         | Value  | Meaning                                  |
|-------------------|-------:|------------------------------------------|
| Population size   | 10     | Number of chromosomes in each generation |
| Chromosome length | 20 bits| Number of genes in each chromosome       |
| Generations       | 30     | Number of evolutionary iterations        |
| Mutation rate     | 0.01   | Probability that each bit is flipped     |

## 3. Initial population

The program generates the initial population randomly: each of the 10 chromosomes has 20 genes, and each gene is randomly `0` or `1`.

On average, a random chromosome has about 10 ones and 10 zeros, so both problems start at a fitness of around 10.

## 4. Main steps of the Genetic Algorithm

### Step 1: Evaluate fitness

For each chromosome, the program counts the genes it is looking for: the `1`s for OneMax, or the `0`s for ZeroMax. The algorithm uses these values to find the best chromosome in the population.

### Step 2: Selection --- Roulette Wheel Selection

The program uses `random.choices()` with each chromosome's fitness as its selection weight. Two parents are selected for each mating operation.

A chromosome with higher fitness has a greater probability of being selected. A chromosome with fitness 0 (one that has none of the wanted bits) has no chance of being selected while the total population fitness is positive.

Selection samples from the old population and does not remove anything from it, so the same chromosome can be chosen as a parent more than once.

### Step 3: Crossover --- Single-point crossover

A random crossover point is selected between bit positions 1 and 19. The two parents exchange the portions after that point to produce two children.

For example, with a shorter chromosome and the crossover point after the fourth bit:

- Parent 1: `1011|0010`
- Parent 2: `0100|1101`

After crossover:

- Child 1: `10111101`
- Child 2: `01000010`

The example illustrates the operation; the actual parents and crossover point are chosen randomly by the program.

### Step 4: Mutation --- Bit-flip mutation

Each bit in a child is independently checked against the mutation rate. If a bit is selected, it is flipped: `0` becomes `1` and `1` becomes `0`.

Mutation introduces variation and can fix a bit that crossover alone cannot, especially near the end of the run when most chromosomes look alike.

### Step 5: Elitism

At the start of each generation, the current best chromosome is copied directly into the new population. This prevents the best solution found so far from being lost through crossover or mutation.

### Step 6: Replace the population and report progress

The children are added to a separate list called the new population. It starts with the elite chromosome, and children are added two at a time until it has at least 10 chromosomes. Because 1 elite plus pairs of children gives an odd number, the program creates 11 and keeps the first 10.

The new population then **replaces the whole old population**. The parents are not kept unless they were copied by elitism.

The program then finds and prints the best chromosome of the new population with its fitness. The algorithm repeats these steps for 30 generations.

## 5. Comparing OneMax and ZeroMax

The two programs differ in one place only:

| Part of the program | OneMax                    | ZeroMax                    |
|---------------------|---------------------------|----------------------------|
| Fitness             | count of `1`s             | count of `0`s              |
| Best chromosome     | all `1`s                  | all `0`s                   |
| Everything else     | same                      | same                       |

This works because the GA never looks at what the genes mean. It only compares fitness values. The two problems are mirror images of each other, so a correct OneMax program becomes a correct ZeroMax program by changing the fitness function.

An important point is that **all parts of the GA must agree on which direction is better**. Selection, elitism and the choice of the best chromosome all use the same fitness, and higher is better everywhere. If one part prefers the opposite direction (for example, elitism keeps the chromosome with the fewest wanted bits while selection prefers the most), the algorithm works against itself.

## 6. Final result

After the last generation, the program prints the best chromosome and its fitness.

The theoretical optimum is a fitness of 20. With a population of 10, 30 generations and a mutation rate of 0.01, the program often gets very close to 20 but does not always reach it. A Genetic Algorithm is stochastic, so the result can vary because the initial population, parent selection, crossover points and mutation are all random.

## 7. How to run the exercise

Organize the files in these separate folders:

```text
Genetic Algorithm/
├── code/
│   ├── one_max.py
│   └── zero_max.py
└── explanation/
    └── one_max_and_zero_max.md
```

To run each program, open a terminal in the `Genetic Algorithm` folder and execute:

```bash
python code/one_max.py
python code/zero_max.py
```

## 8. Points to remember

- A chromosome is a list of 20 bits.
- Fitness counts the bits the problem is looking for.
- OneMax and ZeroMax are the same problem with the fitness reversed.
- Selection favors chromosomes with higher fitness.
- Crossover combines information from two parents.
- Mutation introduces random changes.
- Elitism keeps the best chromosome in the next generation.
- The new population replaces the old one completely.
- Every part of the GA must treat "better" in the same direction.
