# Genetic Algorithm: Evolving a User-Entered Word

## Exercise

Implement a Genetic Algorithm (GA) in Python that evolves a string until it
matches a word entered by the user.

The Python implementation is stored separately at
[`../code/target_string.py`](../code/target_string.py). This document explains
the program; it intentionally does not reproduce the full source code.

When the program starts, it prompts:

```text
Enter a word:
```

For example, entering `GENETIC` makes `GENETIC` the target for that run. The
target is not fixed in the source code, so a different word can be entered
each time the program is run.

## 1. Problem representation

The program represents each character using 7 bits. A chromosome is a
concatenation of these 7-bit character codes, and its length depends on the
number of characters in the entered word:

$$\text{chromosome length}=7 \times \text{target word length}$$

For example, the 7-bit ASCII code for `A` is `1000001`. A chromosome for a
seven-character target therefore contains 49 bits.

The program decodes a chromosome by splitting it into 7-bit groups and
converting each group to a character. This representation works for
7-bit ASCII characters. Use ordinary ASCII text (preferably printable
characters) for the target; characters outside that range cannot be
represented by this encoding.

## 2. GA parameters

| Parameter         | Value                | Meaning                                             |
|-------------------|---------------------:|-----------------------------------------------------|
| Population size   | 100                  | Number of chromosomes in each generation           |
| Chromosome length | 7 bits per character | Total number of bits depends on the entered word   |
| Generations       | 1000                 | Maximum number of generations                      |
| Mutation rate     | 0.01                 | Probability that each bit is flipped               |

For a target with $n$ characters, each chromosome has $7n$ bits.

## 3. Initial population

The program creates 100 random chromosomes. Each chromosome has the number
of bits required for the entered target, and each bit is randomly `0` or
`1`.

The initial chromosomes usually decode to characters that do not form
meaningful words. The GA gradually favors strings whose characters match
the target.

## 4. Fitness function

Fitness counts how many characters match the target in the same position:

$$\operatorname{fitness}(s)=
\sum_{i=0}^{n-1}
\begin{cases}
1 & \text{if } s_i=t_i \\
0 & \text{otherwise}
\end{cases}$$

Here, $s$ is the decoded candidate, $t$ is the user-entered target, and
$n$ is the target length. A higher fitness is better. The best possible
fitness is the number of characters in the target.

For example, if the target is `GENETIC`:

| Candidate | Matching positions | Fitness |
|-----------|--------------------|--------:|
| `GENERIC` | 6                  | 6       |
| `GENETIC` | 7                  | 7       |

The fitness function rewards matching characters at their correct
positions; having the same letters in a different order does not earn the
same score.

## 5. Main steps of the Genetic Algorithm

### Step 1: Decode the chromosome

The chromosome is split into 7-bit groups. Each group is converted from
binary to an integer, then to its corresponding character.

### Step 2: Evaluate fitness

The decoded candidate is compared with the target one position at a time.
The program adds one point for each matching character.

### Step 3: Selection --- Roulette Wheel Selection

The program uses `random.choices()` to select two parents. A chromosome's
selection weight is its fitness plus one:

$$\text{selection weight}=\text{fitness}+1$$

A better-matching chromosome is therefore more likely to be selected, but
even a chromosome with fitness zero still has a chance to become a parent.
The same chromosome can be selected more than once.

### Step 4: Crossover --- Single-point crossover

The program chooses a crossover point at a character boundary and exchanges
the parts after that point between the two parents. The point is selected
from after the first character through the end of the chromosome. If the
point is at the end, the children are unchanged copies of their respective
parents.

For illustration, using a shorter 4-character chromosome with the
crossover point after the first character:

- Parent 1: `G|ENE`
- Parent 2: `A|BCD`

After crossover:

- Child 1: `GBCD`
- Child 2: `AENE`

If the crossover point is at the end, no characters are exchanged. The
actual parents and crossover point are chosen randomly.

### Step 5: Mutation --- Bit-flip mutation

Each bit in a child has a 1% chance of being flipped:

- `0` changes to `1`.
- `1` changes to `0`.

Mutation introduces variation, allowing the algorithm to explore
chromosomes that were not directly produced by selection and crossover.
Since mutation is applied to individual bits, it can also change the
decoded character.

### Step 6: Elitism and population replacement

The best chromosome in the current population is copied into the next
population unchanged. This is called **elitism** and protects the best
candidate found in that generation from being lost through crossover or
mutation.

The program then adds children in pairs until the new population has at
least 100 chromosomes, and keeps the first 100. The new population replaces
the old one.

### Step 7: Check for a match and report progress

At the start of each generation, the program prints that population's best
chromosome, decoded candidate, and fitness. If its fitness equals the
target length, every character matches and the loop stops early.

The first progress line describes the initial random population. Each later
line describes the population produced by the previous iteration. If no
perfect match is found, the algorithm stops after 1000 generations.

## 6. Final result

After the loop, the program prints the best chromosome in the final
population, the target word, the generated word, and its fitness. A perfect
match has a fitness equal to the target length.

A Genetic Algorithm is stochastic: the initial population, parent
selection, crossover points, and mutation are random. Therefore, the
number of generations needed and the final result can vary between runs.
The program may finish its generation limit without finding an exact match,
especially for longer targets.

## 7. How to run the exercise

Organize the files in these separate folders:

```text
Genetic Algorithm/
├── code/
│   └── target_string.py
└── explanation/
    └── target_string.md
```

Open a terminal in the `Genetic Algorithm` folder and run:

```bash
python code/target_string.py
```

When prompted, enter a target word and press Enter. To try another target,
run the program again.

## 8. Points to remember

- The user chooses the target when the program starts.
- Each character is represented by 7 bits, so chromosome length depends on
  the target length.
- Fitness counts characters that match in the correct positions.
- Selection favors candidates with higher fitness while still allowing
  every candidate a chance to be selected.
- Crossover exchanges chromosome sections at a character boundary.
- Mutation flips individual bits.
- Elitism carries the best chromosome into the next generation.
- The program stops on a perfect match or after 1000 generations.
- Results can vary between runs because the GA uses random operations.
