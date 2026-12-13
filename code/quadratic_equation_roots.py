'''
Find integer values of x between 0 and 31 that solve x^2 - 9x + 20 = 0
'''
import random

POPULATION_SIZE = 10
CHROMOSOME_LENGTH = 5
GENERATION = 20
MUTATION_RATE = 0.01

#initail population
def create_population():
  population = [
    ''.join(random.choices('01', k = CHROMOSOME_LENGTH)) for _ in range(POPULATION_SIZE)
  ]
  return population

#decode
def decode(chromosome):
  return int(chromosome, 2)

#fitness
def fitness(chromosome):
  x = decode(chromosome)
  funct_value = x**2 - 9*x + 20
  return abs(funct_value)

#Roulette Wheel Selection
def selection(population):
  fitness_value = [
    fitness(chr) for chr in population
  ]
  fitness_value_inv = [
    1/(f+1) for f in fitness_value
  ]
  return random.choices(
    population,
    weights=fitness_value_inv,
    k = 2
  )

#single point crossover
def crossover(parent1, parent2):
  point = random.randint(1, CHROMOSOME_LENGTH-1)
  ch1 = parent1[:point] + parent2[point:]
  ch2 = parent2[:point] + parent1[point:]
  return ch1, ch2

#mutation
def mutation(chromosome):
  mutation = ''
  for gene in chromosome:
    if random.random() < MUTATION_RATE:
      mutation += '0' if gene == '1' else '1'
    else:
      mutation += gene
  return mutation

#GA Quandratic equation roots
def main_genetic_algorithm():
  population = create_population()
  for generation in range(GENERATION):
    best = min(
      population,
      key=lambda chr: fitness(chr)
    )
    print(f"Generation {generation+1} x={decode(best)} fitness={fitness(best)}")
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
  print("================ Answer ===================")
  print("chromosome:",best)
  print("x:",decode(best))
  print("fitnest:",fitness(best))

main_genetic_algorithm()