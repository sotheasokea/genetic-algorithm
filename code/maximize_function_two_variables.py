'''
Maximize f(x, y) = x**2 -x*y + y**2; 0<=x,y<=15
'''

import random

CHROMOSOME_LENGHT = 8
POPULATION_SIZE = 6
GENERATIONS = 20
MUTATION_RATE = 0.02

#fitness
def fitness(x, y):
  return x**2 -x*y + y**2

#initial population
def create_population():
  return [
    [random.randint(0, 1) for _ in range(CHROMOSOME_LENGHT)]
    for _ in range(POPULATION_SIZE)
  ]

#decode
def decode(chromosome):
  x = int(''.join(map(str, chromosome[:4])), 2)
  y = int(''.join(map(str, chromosome[4:])), 2)
  return x, y

# population = create_population()
# for chromosome in population:
#   x, y = decode(chromosome)
#   print(chromosome, "x =", x, "y =", y, "f(x,y) =", fitness(x, y))

#Roullete Wheel selection
def selection(population):
  fitness_value = [
    fitness(*decode(chr)) for chr in population
  ]
  return random.choices(
    population,
    weights = fitness_value,
    k = 2
  )

#single-point crossover
def crossover(p1, p2):
  point = random.randint(1, CHROMOSOME_LENGHT -1)

  ch1 = p1[:point] + p2[point:]
  ch2 = p2[:point] + p1[point:]
  return ch1, ch2

#mutation
def mutation(chromosome):
  mutation = []
  for bit in chromosome:
    if random.random() < MUTATION_RATE:
      mutation.append(1 if bit == 0 else 0)
    else:
      mutation.append(bit)
  return mutation

#Main GA
def ga_max_funct_two_var():
  population = create_population()

  for generation in range(GENERATIONS):
    best = max(
      population,
      key=lambda ch: fitness(*decode(ch))
    )
    new_population = [best]

    while len(new_population) < POPULATION_SIZE:
      parent1, parent2 = selection(population)
      child1, child2 = crossover(parent1, parent2)
      child1 = mutation(child1)
      child2 = mutation(child2)

      new_population.extend([child1, child2])
    population = new_population[:POPULATION_SIZE]
    best = max(population, key = lambda ch: fitness(*decode(ch)))
    x, y = decode(best)
    print(
          f"Generation {generation+1} "
          f"x = {x}, y = {y}, f(x, y) = {fitness(x, y)}"
    )
  best = max(
    population,
    key=lambda ch: fitness(*decode(ch))
  )
  x, y = decode(best)
  print("\nBest Solution:")
  print("Chromosome:", best)
  print("x, y =", decode(best))
  print("Maximum fitnest:", fitness(*decode(best)))

ga_max_funct_two_var()