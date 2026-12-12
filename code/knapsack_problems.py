'''
Knapsack Problems 1/0
Given items with weight and value: choose items that give max total value ( highest price )
'''

import random

N_ITEMS = 8
MAX_WEIGHT = 35
POPULATION_SIZE = 10
CHROMOSOME_LENGTH = 8 # total item
GENERATIONS = 50
MUTATION_RATE = 0.01
#items[weight, value]

items = [
  [12, 7, 11, 8, 9, 6, 5, 14],
  [24, 13, 23, 15, 16, 11, 9, 28]
]

#create population
def create_population():
  return [[random.randint(0, 1) for _ in range(N_ITEMS)] for _ in range(POPULATION_SIZE)]

#total weight
def total_weight(chromosome):
  return sum(gene*w for gene, w in zip(chromosome, items[0]))

#fitness
def fitness(chromosome):
  value = sum(gene*v for gene, v in zip(chromosome, items[1]))
  return value if total_weight(chromosome) <= MAX_WEIGHT else 0

#Roulette Wheel Selection
def selection(population):
  fitness_values = [
    fitness(ch) for ch in population
  ]
  if sum(fitness_values) == 0:
    return random.choices(population, k=2)
  # choose 2 chromosome to be parent base on weight
  return random.choices(
    population,
    weights = fitness_values,
    k = 2 
  )

#single-point crossover
def crossover(parent1, parent2):
  point = random.randint(1, CHROMOSOME_LENGTH -1)

  child1 = parent1[:point] + parent2[point:]
  child2 = parent2[:point] + parent1[point:]

  return child1, child2

#Bit-Flip mutation
def mutation(chromosome):
  return [1 - bit if random.random() < MUTATION_RATE else bit
          for bit in chromosome]

#Main Genetic Algorithm
def genetic_algorithm():
  population = create_population()
  # print(population)
  # print("==================")
  for generation in range(GENERATIONS):
    #find best solution
    best = max(
      population,
      key = lambda ch: fitness(ch)
    )

    new_population = [best] # Elitism
    
    while len(new_population) < POPULATION_SIZE:
      parent1, parent2 = selection(population)

      child1, child2 = crossover(parent1, parent2)

      child1 = mutation(child1)
      child2 = mutation(child2)

      new_population.extend([child1, child2])

    # population = new_population[:POPULATION_SIZE]
    # print("=========New Population=========")
    # print(population)
    # print("==================")
    best = max(population, key = lambda ch: fitness(ch))
    
    print(
      f"Generation {generation+1} "
      f"x = {best}, weight = {total_weight(best)}, f(x) = {fitness(best)}"
    )
  best = max(population, key = lambda ch: fitness(ch))
  
  print("\nBest Solution:")
  print("Chromosome:", best)
  print("Total weight:", total_weight(best))
  print("Maximum fitness:", fitness(best))

genetic_algorithm()