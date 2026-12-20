# Genetic Algorithm: Task Assignment

## Exercise

Use a Genetic Algorithm (GA) to assign 8 tasks with different durations to
3 workers. Every task must be assigned to exactly one worker. The goal is to
minimize the number of hours worked by the busiest worker.

The task durations are:

```text
TASK = [5, 10, 8, 2, 8, 9, 7, 1]
```

The total duration is:

$$5+10+8+2+8+9+7+1=50\text{ hours}$$

The Python implementation is stored separately at
[../code/task_assignment.py](../code/task_assignment.py). This document
explains both the Genetic Algorithm and the brute-force comparison.

## 1. Problem representation

Each solution is an integer chromosome with 8 genes. Each gene corresponds
to one task in the same position:

```text
Chromosome: [0, 0, 1, 0, 2, 2, 1, 1]
```

A gene is the worker assigned to that task:

- `0` means worker 0.
- `1` means worker 1.
- `2` means worker 2.

For the chromosome above:

| Task | Duration | Worker |
|-----:|---------:|-------:|
| 1    | 5        | 0      |
| 2    | 10       | 0      |
| 3    | 8        | 1      |
| 4    | 2        | 0      |
| 5    | 8        | 2      |
| 6    | 9        | 2      |
| 7    | 7        | 1      |
| 8    | 1        | 1      |

The worker-hour totals are:

$$
\begin{aligned}
\text{worker 0}&=5+10+2=17\\
\text{worker 1}&=8+7+1=16\\
\text{worker 2}&=8+9=17
\end{aligned}
$$

The busiest worker has 17 hours.

## 2. Fitness

The program calculates three worker totals and then uses the largest total
as the fitness:

$$
\text{fitness}=\max(\text{worker 0 hours},\text{worker 1 hours},
\text{worker 2 hours})
$$

Smaller fitness is better because the objective is to reduce the busiest
worker's load.

For the example chromosome:

$$
\text{fitness}=\max(17,16,17)=17
$$

A fitness of 17 means that no worker has more than 17 hours.

The total work is 50 hours. Because there are 3 workers, the theoretical
minimum possible maximum load is at least:

$$\left\lceil\frac{50}{3}\right\rceil=17$$

Therefore, a fitness of 17 is optimal for this exercise.

## 3. GA parameters

| Parameter         | Value | Meaning                                  |
|-------------------|------:|------------------------------------------|
| Population size   | 20    | Chromosomes in each generation           |
| Chromosome length | 8     | One gene for each task                   |
| Generations       | 100   | Number of evolutionary iterations        |
| Mutation rate     | 0.05  | Probability that each gene is mutated    |
| Workers           | 3     | Worker IDs are 0, 1, and 2               |

The mutation rate of 0.05 means that each gene has a 5% chance of being
changed whenever mutation is applied.

## 4. Main steps of the Genetic Algorithm

### Step 1: Create the initial population

The program creates 20 random chromosomes. Each chromosome contains 8
random integers from 0 to 2:

```text
[random worker 0/1/2, ..., random worker 0/1/2]
```

Every task is assigned because every gene has one of the three worker
IDs.

### Step 2: Calculate worker hours

`total_working_hours()` initializes three totals to zero. It loops through
the 8 genes:

- If the gene is 0, the task duration is added to worker 0.
- If the gene is 1, the task duration is added to worker 1.
- If the gene is 2, the task duration is added to worker 2.

The function returns the three totals in the order `(worker0, worker1,
worker2)`.

### Step 3: Evaluate fitness

The `fitness()` function calls `total_working_hours()` and returns the
largest of the three totals.

The program uses `min()` to find the best chromosome in the current
population. A smaller fitness is better.

### Step 4: Selection --- Roulette Wheel Selection

The program converts each chromosome's fitness into a selection weight:

$$
\text{score}=\text{fitness}+1,\qquad
\text{weight}=\frac{1}{\text{score}}
$$

The `+1` prevents division by zero if a chromosome has fitness 0. A
chromosome with a smaller fitness receives a larger weight and is more
likely to be selected.

`random.choices()` selects two parents. Selection samples from the old
population without removing anything, so the same chromosome can be
selected as both parents.

### Step 5: Crossover --- Single-point crossover

The program chooses a random crossover point between gene positions 1 and
7. It exchanges the portions after that point.

For example, if the parents are:

```text
Parent 1: [0, 0, 1, 0 | 2, 2, 1, 1]
Parent 2: [2, 1, 1, 2 | 0, 0, 1, 0]
```

the crossover result is:

```text
Child 1: [0, 0, 1, 0, 0, 0, 1, 0]
Child 2: [2, 1, 1, 2, 2, 2, 1, 1]
```

The actual crossover point and parents are chosen randomly.

### Step 6: Mutation

Each gene in a child is checked independently. If the random value is less
than 0.05, the gene changes to one of the other two worker IDs:

- `0` can become `1` or `2`.
- `1` can become `0` or `2`.
- `2` can become `0` or `1`.

The mutation code uses `random.choice("02")` for a gene with value 1,
which returns either `"0"` or `"2"` as a string. `int()` converts that
string to an integer.

Mutation is important because it can introduce a worker assignment that
the parents did not contain.

### Step 7: Elitism and population replacement

At the beginning of each generation, the program finds the best chromosome
in the current population and copies it unchanged into the new population.

The program then selects parents, creates two children, mutates them, and
adds both children to the new population. This continues until the new
population has at least 20 chromosomes.

Because the new population starts with 1 elite and adds children two at a
time, it can reach 21 chromosomes. The program keeps only the first 20
with:

```python
population = new_population[:POPULATION_SIZE]
```

The next generation therefore replaces the complete old population, except
that the best chromosome is preserved by elitism.

### Step 8: Repeat and print progress

The program repeats the evaluation, selection, crossover, mutation, and
replacement steps for 100 generations.

At the beginning of each generation, it prints:

- the generation number;
- the best chromosome in the current population;
- that chromosome's fitness.

After the last generation, it prints the best chromosome from the final
population, the three worker-hour totals, and the busiest-worker hours.

## 5. Brute-force algorithm

The brute-force method checks every possible assignment instead of using
evolution.

There are 3 possible worker IDs for each of the 8 tasks, so the search
space contains:

$$3^8=6561\text{ possible chromosomes}$$

The program uses:

```python
itertools.product(range(3), repeat=CHROMOSOME_SIZE)
```

`itertools.product()` generates every tuple of length 8 where each value
is 0, 1, or 2. This includes every possible assignment.

For each generated chromosome:

1. `fitness()` calculates the busiest-worker hours.
2. If the fitness is lower than the current best, it becomes the new
   best and the optimal-count is reset to 1.
3. If the fitness equals the current best, the optimal-count is increased
   by 1.

The program initializes `best_cost` to infinity so that the first
chromosome is always accepted as the best. It also initializes
`best_chromosome` to `None`, but it is replaced when the first chromosome
is processed.

At the end, the program prints:

- `Best cost`: the minimum busiest-worker hours;
- `Best chromosome`: one optimal assignment;
- `Worker hours`: the three worker totals for that chromosome;
- `Number of optimal assignments`: how many chromosomes have the same
  minimum cost.

The brute-force result is a reliable comparison for the GA because it
checks the entire search space.

## 6. Current result

The total work is 50 hours, and the lower bound is 17 hours. The brute-force
search finds a minimum cost of 17.

One optimal chromosome is:

```text
(0, 0, 1, 0, 1, 2, 2, 1)
```

Its worker totals are:

```text
(17, 17, 16)
```

The GA may print a different optimal chromosome because multiple
assignments have the same cost. For example, the chromosome:

```text
[0, 0, 1, 0, 2, 2, 1, 1]
```

also gives worker totals `(17, 16, 17)`.

The brute-force program reports 60 optimal assignments for this task data.
The exact chromosome printed by brute force can be the first one found
among those 60, because `itertools.product()` generates chromosomes in a
fixed order.

## 7. How to run the exercise

Organize the files in these separate folders:

```text
Genetic Algorithm/
├── code/
│   └── task_assignment.py
└── explanation/
    └── task_assignment.md
```

To run the program, open a terminal in the `Genetic Algorithm` folder and
execute:

```bash
python code/task_assignment.py
```

The program first runs the Genetic Algorithm and then runs the brute-force
comparison.

## 8. Points to remember

- A chromosome has one integer gene for each task.
- Gene values 0, 1, and 2 represent the three workers.
- Fitness is the busiest worker's hours; smaller is better.
- The lower bound is `ceil(total task hours / number of workers)`.
- Roulette-wheel selection favors chromosomes with smaller fitness.
- Crossover combines the genes of two parents.
- Mutation changes a gene to a different worker ID.
- Elitism preserves the best chromosome in the next generation.
- The GA is stochastic, so different runs can print different optimal
  chromosomes.
- Brute force checks all $3^8=6561$ assignments and proves the optimum
  for this small exercise.
