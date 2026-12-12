'''
Evolve a 20-bit string to contain as many 1s as possible. Fitness is the number of 1s.
'''

import random

POP_SIZE = 10
NUM_LENGHT = 20
MUTATION_RATE = 0.01
GENERATION = 30

#initial population
def create_population():
  return [
    [random.randint(0, 1) for _ in range(NUM_LENGHT)]
    for _ in range(POP_SIZE)
  ]

#roulete wheel selection
def selection(population):
  fitness_value = [fitness(chr) for chr in population]
  return random.choices(
    population,
    weights = fitness_value,
    k = 2
  )

#fitness
def fitness(chromosome):
  return chromosome.count(0)

#decode
def decode(x):
  return int(''.join(map(str, x)), 2)

#crossover
def crossover(p1, p2):
  point = random.randint(1, NUM_LENGHT-1)
  ch1 = p1[:point] + p2[point:]
  ch2 = p2[:point] + p1[point:]
  return ch1, ch2

#mutation
def mutation(pop):
  mutate = []
  for bit in pop:
    if random.random() < MUTATION_RATE:
      mutate.append(1 if bit == 0 else 0 )
    else:
      mutate.append(bit)
  return mutate

#main algorithm
def ga_one_max():
  population = create_population()
  # print(population)
  for generation in range(GENERATION):
    best = max(
      population,
      key=lambda ch: fitness(ch)
    )
    new_population = [best]
    while len(new_population) < POP_SIZE:
      parent1, parent2 = selection(population)
      child1, child2 = crossover(parent1, parent2)
      child1 = mutation(child1)
      child2 = mutation(child2)
      new_population.extend([child1, child2])
    population = new_population[:POP_SIZE]
    best = max(
      population,
      key=lambda ch: fitness(ch)
    )
    x = decode(best)
    print(f"Generation {generation+1} chromosome = {best} -> x={x} fitness={fitness(best)}")

  #answer
  print("==============Last Generation===============")
  best = max(
    population,
    key=lambda ch: fitness(ch)
  )
  x = decode(best)
  print(f"Generation {generation+1} chromosome = {best} -> x={x} fitness={fitness(best)}")
    
ga_one_max()