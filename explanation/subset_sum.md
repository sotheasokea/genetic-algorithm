# Genetic Algorithm: Subset Sum

## Exercise

Use a Genetic Algorithm (GA) to choose a subset of 10 given numbers whose
sum is exactly a target value.

The Python implementation is stored separately at
[../code/subset_sum.py](../code/subset_sum.py). This document explains the
program; it does not reproduce the full source code.

## 1. Problem representation

The program uses one bit for each of the 10 numbers:

```text
Chromosome: [0, 0, 1, 1, 0, 1, 0, 0, 1, 1]
```

Each bit corresponds to one number in the same position:

- `1` means include the number.
- `0` means exclude the number.

The selected numbers do not have to be consecutive. Any combination of the
10 numbers can be represented by a chromosome.

For the current numbers:

```text
NUMBERS = [3, -7, 2, -8, 5, 4, 6, -1, 9, 10]
```

the chromosome:

```text
[0, 0, 1, 1, 0, 1, 0, 0, 1, 1]
```

selects:

```text
[2, -8, 4, 9, 10]
```

The subset sum is:

$$2-8+4+9+10=17$$

## 2. Fitness

The current target is:

```text
TARGET_NUMBER = 37
```

The fitness is the absolute difference between the subset sum and the
target:

$$\text{fitness}=\lvert \text{subset sum}-37\rvert$$

Smaller fitness is better. A fitness of 0 means the subset sum exactly
matches the target.

For the chromosome in Section 1, the fitness is:

$$\lvert 17-37\rvert=20$$

It is not an exact solution for the current target.

## 3. GA parameters

| Parameter         | Value | Meaning                                  |
|-------------------|------:|------------------------------------------|
| Population size   | 20    | Chromosomes in each generation           |
| Chromosome length | 10    | One bit for each given number            |
| Generations       | 50    | Number of evolutionary iterations        |
| Mutation rate     | 0.01  | Probability that each bit is flipped     |

The mutation rate of 0.01 means that each bit has a 1% chance of changing
from `0` to `1` or from `1` to `0` whenever mutation is applied.

## 4. Main steps

1. **Create the initial population.** Generate 20 random chromosomes,
   where each chromosome contains 10 random bits.
2. **Evaluate fitness.** Decode each chromosome into a subset, calculate
   its sum, and compute the absolute difference from the target.
3. **Select parents.** The program uses roulette-wheel selection. It
   converts the minimization fitness into a selection weight:

   $$\text{weight}=\frac{1}{\text{fitness}+1}$$

   A chromosome with a smaller fitness gets a larger weight.
4. **Crossover.** Choose a random point from 1 to 9 and exchange the
   portions after that point between two parents.
5. **Mutate.** Independently flip each child bit with probability 0.01.
6. **Preserve the best.** Copy the best chromosome from the current
   population unchanged into the next population.
7. **Repeat and report.** The program prints the best chromosome, subset
   sum, and fitness for each generation. It also prints the best result
   from the final population.

## 5. Best possible result

The current numbers and target have one exact solution:

| Item            | Value                                      |
|-----------------|--------------------------------------------|
| Chromosome      | `[1, 0, 0, 0, 1, 1, 1, 0, 1, 1]`          |
| Selected subset | `[3, 5, 4, 6, 9, 10]`                      |
| Subset sum      | 37                                         |
| Fitness         | 0                                          |

The exact calculation is:

$$3+5+4+6+9+10=37$$

The GA is stochastic. A particular run may find this solution in a
different generation, or it may not find an exact solution within 50
generations.

## 6. Running and changing the exercise

Organize the files in these separate folders:

```text
Genetic Algorithm/
├── code/
│   └── subset_sum.py
└── explanation/
    └── subset_sum.md
```

To run the program, open a terminal in the `Genetic Algorithm` folder and
execute:

```bash
python code/subset_sum.py
```

### Change the given numbers and target

The current values are stored as constants near the top of the Python file:

```python
NUMBERS = [3, -7, 2, -8, 5, 4, 6, -1, 9, 10]
TARGET_NUMBER = 37
```

To use another exercise, change these two values. The list must contain
exactly 10 numbers because `CHROMOSOME_SIZE` is 10.

For example:

```python
NUMBERS = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
TARGET_NUMBER = 30
```

### Use user input

The program can also ask the user to enter the numbers and target instead
of using fixed constants.

For example, the input section could be changed to:

```python
NUMBERS = list(map(int, input("Enter 10 numbers: ").split()))
TARGET_NUMBER = int(input("Enter the target: "))
```

The user would then enter 10 integers separated by spaces, followed by the
target integer.

The program should validate that `len(NUMBERS) == CHROMOSOME_SIZE` before
running the GA. Otherwise, the chromosome may not match the number of
values.

## 7. Points to remember

- A chromosome contains one bit for each given number.
- `1` includes the number and `0` excludes it.
- The selected numbers do not need to be consecutive.
- Fitness is the absolute difference from the target; smaller is better.
- A fitness of 0 means an exact subset sum was found.
- Roulette-wheel selection uses inverse fitness to favor better
  chromosomes.
- Crossover combines information from two parents.
- Mutation flips bits and introduces variation.
- Elitism preserves the best chromosome found so far.
- The given numbers and target can be changed in the constants or entered
  by the user.
