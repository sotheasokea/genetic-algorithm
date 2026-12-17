# Genetic Algorithm: Largest Number with Digit Sum 15

## Exercise

Implement a Genetic Algorithm (GA) in Python to find the largest number below 1000 whose decimal digits add up to 15.

The Python implementation is stored separately at [../code/digit_sum.py](../code/digit_sum.py). This document explains the program; it intentionally does not reproduce the full source code.

## 1. Problem representation

A 10-bit binary chromosome represents a decimal integer from 0 to 1023:

- `0000000000` represents 0.
- `1111000000` represents 960.
- `1111111111` represents 1023.

Each binary string is a **chromosome**, and each bit is a **gene**. The program decodes the chromosome using binary-to-decimal conversion.

The search should consider only numbers below 1000. The objective is:

$$\text{maximize } x,\qquad x<1000,\qquad \text{sum of decimal digits of }x=15$$

For example:

| Chromosome | Decoded number | Decimal digits | Digit sum |
|:----------:|---------------:|:--------------:|----------:|
| `1111000000` | 960 | 9, 6, 0 | 15 |
| `1110110111` | 951 | 9, 5, 1 | 15 |
| `1110001010` | 906 | 9, 0, 6 | 15 |
| `1111101000` | 1000 | 1, 0, 0, 0 | 1 |

The final chromosome `1111101000` is outside the allowed range because it decodes to 1000.

## 2. GA parameters

The program uses the following parameters:

| Parameter | Value | Meaning |
|-----------|------:|---------|
| Population size | 80 | Number of chromosomes in each generation |
| Chromosome length | 10 bits | Number of genes in each chromosome |
| Generations | 100 | Number of evolutionary iterations |
| Mutation rate | 0.25 | Probability that each bit is flipped |

The 10-bit representation is larger than the required range. It can represent values from 0 to 1023, so the fitness function must penalize values from 1000 to 1023.

## 3. Initial population

The program creates 80 random chromosomes. Every bit is independently selected as `0` or `1`.

The random population usually contains many numbers whose digit sum is not 15. The GA uses fitness to guide the population toward the desired digit sum and then toward a larger valid number.

## 4. Main steps of the Genetic Algorithm

### Step 1: Decode the chromosome

The binary chromosome is converted into a decimal number. For example:

$$1111000000_2=960_{10}$$

The decoded number is used by the fitness function.

### Step 2: Calculate the digit sum

The program converts the decoded number to a string and adds each decimal digit:

$$960 \rightarrow 9+6+0=15$$

This is the important distinction between the chromosome and the objective. The GA operates on binary chromosomes, but the digit sum is calculated from the decoded decimal number.

### Step 3: Evaluate fitness

The program uses a **minimization** fitness:

$$\text{fitness}(x)=1000\cdot|\text{digit sum}(x)-15|+(999-x)$$

For a valid number whose digit sum is 15:

$$\text{fitness}(x)=999-x$$

Therefore, among valid numbers, a larger decoded number has a smaller fitness. For example:

| Number | Digit sum | Distance from 15 | Fitness |
|-------:|----------:|-----------------:|--------:|
| 906 | 15 | 0 | 93 |
| 951 | 15 | 0 | 48 |
| 960 | 15 | 0 | 39 |

The fitness is lower for 960 than for 951 or 906, so the algorithm prefers 960.

The program also gives numbers `>= 1000` a very large fitness:

$$\text{fitness}(x)=10^6+x$$

This makes them undesirable when the algorithm uses `min()` to choose the best chromosome.

### Step 4: Selection --- Roulette Wheel Selection

The program converts each fitness value into a selection weight:

$$\text{weight}(x)=\frac{1}{\text{fitness}(x)+1}$$

Because the fitness is minimized, a chromosome with a smaller fitness receives a larger weight and is more likely to be selected as a parent.

Two parents are selected for each mating operation. Selection samples from the old population, so the same chromosome can be selected more than once.

### Step 5: Crossover --- Single-point crossover

A random crossover point is selected between bit positions 1 and 9. The two parents exchange the portions after that point to produce two children.

For example:

- Parent 1: `1111|000000`
- Parent 2: `1110|110111`

After crossover:

- Child 1: `1111110111`
- Child 2: `1110000000`

The example illustrates the operation; the actual parents and crossover point are chosen randomly.

### Step 6: Mutation --- Bit-flip mutation

Each bit in a child is independently checked against the mutation rate. If selected, the bit is flipped:

- `0` becomes `1`.
- `1` becomes `0`.

With a mutation rate of 0.25, each bit has a 25% chance of changing whenever mutation is applied. The high mutation rate gives the population more variation, which helps explore different decoded numbers.

### Step 7: Elitism

At the start of each generation, the current best chromosome is copied directly into the new population.

This is called **elitism**. It prevents the best chromosome found so far from being lost through crossover or mutation.

### Step 8: Replace the population and report progress

The new population starts with the elite chromosome. Children are added two at a time until it contains 80 chromosomes.

The new population replaces the old population completely. The program prints the best chromosome, decoded number, and fitness for each generation.

The algorithm repeats these steps for 100 generations.

## 5. Final result

The largest number below 1000 whose decimal digits add up to 15 is 960:

$$960 \rightarrow 9+6+0=15$$

The chromosome for 960 is:

$$960_{10}=1111000000_2$$

The theoretical result is:

| Item | Value |
|------|------:|
| Chromosome | `1111000000` |
| Number | 960 |
| Digit sum | 15 |
| Fitness | 39 |

The GA is stochastic, so the final result can vary between runs. A larger population, more generations, and a higher mutation rate increase the chance of reaching 960, but they do not guarantee it.

## 6. How to run the exercise

Organize the files in these separate folders:

```text
Genetic Algorithm/
├── code/
│   └── digit_sum.py
└── explanation/
    └── digit_sum.md
```

To run the program, open a terminal in the `Genetic Algorithm` folder and execute:

```bash
python code/digit_sum.py
```

## 7. Points to remember

- A 10-bit chromosome can represent values from 0 to 1023.
- Decoding converts the binary chromosome into a decimal number.
- The digit sum is calculated from the decoded decimal number.
- The program must reject or heavily penalize values `>= 1000`.
- Smaller fitness is better because the program uses `min()`.
- A valid number with digit sum 15 has fitness `999 - number`.
- Among valid numbers, a larger number has a smaller fitness.
- Selection uses the inverse of fitness because smaller fitness is better.
- Crossover combines information from two parents.
- Mutation introduces random variation.
- Elitism preserves the best chromosome found so far.
- A GA is probabilistic, so one run may not find the exact optimum.
