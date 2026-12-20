'''Task assignment,Assign 8 tasks with different durations to 3 workers so the busiest worker has the least work. Integer encoding, minimizing the maximum'''
import random
import itertools

POPULATION_SIZE = 20
TASK = [5, 10, 8, 2, 8, 9, 7, 1]
CHROMOSOME_SIZE = len(TASK)
GENERATION = 100
MUTATION_RATE = 0.05
WORKERS = 3

#initial population
def create_population():
  return [
    [random.randint(0,2) for _ in range(CHROMOSOME_SIZE)] for _ in range(POPULATION_SIZE)
  ]

#calculate total working hours
def total_working_hours(chromosome):
  worker0_hours = 0
  worker1_hours = 0
  worker2_hours = 0
  for i in range(CHROMOSOME_SIZE):
    if chromosome[i] == 0:
      worker0_hours += TASK[i]
    elif chromosome[i] == 1:
      worker1_hours += TASK[i]
    elif chromosome[i] == 2:
      worker2_hours += TASK[i]
  return worker0_hours, worker1_hours, worker2_hours

#fitness
def fitness(chromosome):
  worker0_hours, worker1_hours, worker2_hours = total_working_hours(chromosome)
  max_one_worker = max(worker0_hours, max(worker1_hours, worker2_hours))
  return max_one_worker

#roulette wheel selection
def selection(population):
  scores = [
    fitness(chr)+1 for chr in population
  ]
  weight = [
    1/s for s in scores
  ]
  return random.choices(
    population,
    weights=weight,
    k=2
  )

#single-point crossover
def crossover(p1, p2):
  point = random.randint(1, CHROMOSOME_SIZE-1)
  ch1 = p1[:point] + p2[point:]
  ch2 = p2[:point] + p1[point:]
  return ch1, ch2

#mutation
def mutation(chromosome):
  mutated_chr = []
  for gene in chromosome:
    if random.random() < MUTATION_RATE:
      if gene == 0:
        mutated_chr.append(random.randint(1,2))
      elif gene == 1:
        mutated_chr.append(int(random.choice("02")))
      elif gene == 2:
        mutated_chr.append(random.randint(0, 1))
    else:
      mutated_chr.append(gene)
  return mutated_chr

#main genetic algorithm
def main_genetic_algorithm():
  population = create_population()
  for generation in range(GENERATION):
    best = min(
      population,
      key=lambda chr: fitness(chr)
    )
    print(f"Generation {generation+1} Chromosome: {best} fitness: {fitness(best)}")
    new_population = [best]
    while len(new_population) < POPULATION_SIZE:
      p1, p2 = selection(population)
      ch1, ch2 = crossover(p1, p2)
      ch1 = mutation(ch1)
      ch2 = mutation(ch2)
      new_population.extend([ch1, ch2])
    population = new_population[:POPULATION_SIZE]
  best = min(
    population,
    key=lambda chr: fitness(chr)
  )
  print("\n----------- Genetic Algorithm -----------")
  print("Task hours:",TASK)
  print("Chromosome:",best)
  print("Total working hours:")
  w0, w1, w2 = total_working_hours(best)
  print(f"worker0 : {w0} hours, worker1 : {w1} hours, worker2 : {w2} hours")
  print("Busiest worker hours: ",max(w0, max(w1, w2)),"hours")

#brute force
def brute_force_algorithm():
  best_cost = float("inf")
  best_chromosome = None
  count_best = 0

  for chromosome in itertools.product(range(3), repeat=CHROMOSOME_SIZE):
    cost = fitness(chromosome)
    if cost < best_cost:
      best_cost = cost
      best_chromosome = chromosome
      count_best = 1
    elif cost == best_cost:
      count_best += 1

  print("Best cost:", best_cost)
  print("Best chromosome:", best_chromosome)
  print("Worker hours:", total_working_hours(best_chromosome))
  print("Number of optimal assignments:", count_best)

print("============ Genetic Algorithm ===============")
main_genetic_algorithm()
print("\n============ Brute force Algorithm ===============")
brute_force_algorithm()