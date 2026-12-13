'''
Find an integer x between 0 and 31 whose square is as close as possible to 200
'''
import random

POPULATION_SIZE = 10
CHROMOSOME_LENGTH = 5
GENERATION = 64
MUTATION_RATE = 0.01

#initial population
def create_population():
  population = [
    [random.randint(0,1) for _ in range(CHROMOSOME_LENGTH)] for _ in range(POPULATION_SIZE)
  ]
  return population

#decode
def decode(chromosome):
  return int(''.join(map(str, chromosome)), 2)

#fitness
def fitness(chromosome):
  fitness_value = abs(decode(chromosome)**2 - 200)
  return fitness_value

#Roulette Wheel Selection
def selection(population):
  fitness_values = [
    fitness(chr) for chr in population
  ]
  fitness_values_inv = [1/f for f in fitness_values]
  return random.choices(
    population,
    weights=fitness_values_inv,
    k=2
  )

#signle point crossover
def crossover(parent1, parent2):
  point = random.randint(1, CHROMOSOME_LENGTH-1)
  child1 = parent1[:point] + parent2[point:]
  child2 = parent2[:point] + parent1[point:]
  return child1, child2

#mutation
def mutation(chromosome):
  mutation = []
  for chr in chromosome:
    if random.random() < MUTATION_RATE:
      mutation.append(0 if chr == 1 else 1)
    else:
      mutation.append(chr)
  return mutation

#GA for closest squared
def ga_cloest_squared():
  population = create_population()
  for generation in range(GENERATION):
    best = min(
      population,
      key=lambda chr: fitness(chr)
    )
    print(f"Generation {generation + 1} x={decode(best)} -> fitness ={fitness(best)}")
    new_population = [best]
    while len(new_population) < POPULATION_SIZE:
      parent1, parent2 = selection(population)
      child1, child2   = crossover(parent1, parent2)
      child1 = mutation(child1)
      child2 = mutation(child2)

      new_population.extend([child1, child2])
    population = new_population[:POPULATION_SIZE]
    best = min(
      population,
      key=lambda chr: fitness(chr)
    )
  print("============ Answer ===========")
  print("Chromosome:",best)
  print("x =",decode(best))
  print("fitness=",fitness(best))

ga_cloest_squared()