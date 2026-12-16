'''
Chinese remainder puzzle,Find x between 0 and 127 so that x mod 3 = 2, x mod 5 = 3 and x mod 7 = 2. Fitness is the number of conditions that are satisfied.
'''
import random

POPULATION_SIZE = 20
CHROMOSOME_SIZE = 7
GENERATION = 50
MUTATION_RATE = 0.1

#initial population
def create_population():
  return [
    ''.join(random.choices("01", k=CHROMOSOME_SIZE)) for _ in range(POPULATION_SIZE)
  ]

#decode
def decode(chromosome):
  return int(chromosome, 2)

#fitness
def fitness(chromosome):
  x = decode(chromosome)
  score = 0
  if x%3 == 2:
    score += 1
  if x%5 == 3:
    score += 1
  if x%7 == 2:
    score += 1
  return score

#roulette wheel selection
def selection(population):
  fitness_value = [
    fitness(chr)+1 for chr in population
  ]
  return random.choices(
    population,
    weights=fitness_value,
    k=2
  )

#signle-point crossover
def crossover(p1, p2):
  point = random.randint(1, CHROMOSOME_SIZE-1)
  ch1 = p1[:point] + p2[point:]
  ch2 = p2[:point] + p1[point:]
  return ch1, ch2

#mutation
def mutation(chromosome):
  mutated = ""
  for gene in chromosome:
    if random.random() < MUTATION_RATE:
      mutated += '1' if gene == '0' else '0'
    else:
      mutated += gene
  return mutated

#main genetic algorithm
def main_genetic_algorithm():
  population = create_population()
  for genereation in range(GENERATION):
    best = max(
      population,
      key=lambda chr: fitness(chr)
    )
    print(f"Generation {genereation+1} chromosome:{best} x={decode(best)} fitness:{fitness(best)}")
    new_population = [best]
    while len(new_population) < POPULATION_SIZE:
      p1, p2 = selection(population)
      ch1, ch2 = crossover(p1, p2)
      ch1 = mutation(ch1)
      ch2 = mutation(ch2)
      new_population.extend([ch1, ch2])
    population = new_population[:POPULATION_SIZE]
  best = max(
    population,
    key=lambda chr: fitness(chr)
  )
  x = decode(best)
  print("Chromosome=", best)
  print("x=",decode(best))
  print("wanted : x mod 3 = 2, x mod 5 = 3 and x mod 7 = 2")
  print("x mod 3 =",x%3)
  print("x mod 5 =",x%5)
  print("x mod 7 =",x%7)
  print("fitness=",fitness(best),"(max=3)")

main_genetic_algorithm()