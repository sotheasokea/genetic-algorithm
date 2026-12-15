# Genetic Algorithm: Coin Change

## Exercise

Use a Genetic Algorithm (GA) to make exactly 63 cents using coins worth 1, 5, 10 and 25 cents, with as few coins as possible. Each coin type can appear from 0 to 7 times.

The Python implementation is stored separately at [../code/coin_change.py](../code/coin_change.py). This document explains the program; it does not reproduce the full source code.

## 1. Problem representation

Each chromosome is a 12-bit string divided into four 3-bit sections:

| Bits | Coin | Count range |
|:----:|-----:|------------:|
| 1–3  | 1 cent  | 0–7 |
| 4–6  | 5 cents | 0–7 |
| 7–9  | 10 cents | 0–7 |
| 10–12 | 25 cents | 0–7 |

For example, the chromosome `011000010010` decodes to `(3, 0, 1, 2)`: three 1-cent coins, no 5-cent coins, one 10-cent coin, and two 25-cent coins.

The program calculates both the total number of coins and their value:

$$\text{coin count}=c_1+c_5+c_{10}+c_{25}$$

$$\text{value}=c_1+5c_5+10c_{10}+25c_{25}$$

## 2. Fitness

The fitness combines the distance from 63 cents with the number of coins:

$$\text{fitness}=10\cdot|\text{value}-63|+\text{coin count}$$

Smaller fitness is better. The factor of 10 makes being closer to 63 cents important while also rewarding solutions that use fewer coins.

For the chromosome above, the total is 63 cents in 6 coins, so its fitness is 6.

## 3. GA parameters

| Parameter | Value | Meaning |
|-----------|------:|---------|
| Population size | 50 | Chromosomes in each generation |
| Chromosome length | 12 bits | Four 3-bit coin counts |
| Generations | 500 | Number of evolutionary iterations |
| Mutation rate | 0.1 | Probability each bit is flipped |

## 4. Main steps

1. **Create the initial population.** Generate 50 random 12-bit chromosomes.
2. **Evaluate fitness.** Calculate the coin count and value for each chromosome, then compute its fitness.
3. **Select parents.** Roulette-wheel selection uses `1 / (fitness + 1)` as each chromosome's weight. Lower-fitness chromosomes therefore have higher selection chances. The `+1` keeps the weight defined even when fitness is zero.
4. **Crossover.** Choose a split at a 3-bit boundary and exchange the suffixes of two parents to create two children. This keeps each 3-bit coin count together.
5. **Mutate.** Independently flip each child bit with probability 0.1.
6. **Preserve the best.** Copy the current generation's best chromosome unchanged into the next population. Add children until the population reaches 50.
7. **Repeat and report.** The program prints the best chromosome before producing each new generation, then prints the best chromosome in the final population.

## 5. Best possible result

Checking all $8^4=4096$ possible coin-count combinations gives a unique best chromosome:

| Chromosome | Coin counts (1, 5, 10, 25 cents) | Total coins | Total value | Fitness |
|:----------:|:---------------------------------:|------------:|------------:|--------:|
| `011000010010` | `(3, 0, 1, 2)` | 6 | 63 cents | 6 |

This confirms that the encoding and fitness function rank the intended answer as the optimum.

**Important:** A Genetic Algorithm is stochastic. The program can finish without finding the optimum on a particular run; elitism preserves the best solution found so far, but does not guarantee that the optimum will be found.

## 6. Running the program

Organize the files in these separate folders:

```text
Genetic Algorithm/
├── code/
│   └── coin_change.py
└── explanation/
    └── coin_change.md
```

To run the exercise, open a terminal in the `Genetic Algorithm` folder and execute:

```bash
python code/coin_change.py
```

## 7. Points to remember

- Each chromosome stores four coin counts, using 3 bits per coin type.
- The fitness is a combination of the distance from 63 cents and the number of coins; smaller is better.
- Roulette-wheel selection uses inverse fitness so better chromosomes are more likely to be selected.
- Crossover happens at coin-count boundaries, keeping each 3-bit count together.
- Mutation flips bits and introduces variation.
- Elitism preserves the best chromosome found so far.
- The GA is stochastic and may not find the optimum in every run.
- The script currently runs the algorithm when imported. To import its functions without starting the search, put the call to `main_genetic_algorithm()` inside an `if __name__ == "__main__":` guard.
