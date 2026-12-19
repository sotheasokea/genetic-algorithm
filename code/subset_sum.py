'''Medium,Subset sum,"Given 10 numbers, choose a subset whose sum is exactly a target value.","Binary encoding, exact-match fitness"'''

import random

NUMBERS = [3, -7, 2, -8, 5, 4, 6, -1, 9, 10] # this can be change
TARGET_NUMBER = 37  # this can be change 
CHROMOSOME_SIZE = 10
POPULATION_SIZE = 20
GENERATION = 50
MUTATION_RATE = 0.01

#initial population
def create_population():
  return [
    [random.randint(0, 1) for _ in range(CHROMOSOME_SIZE)] for _ in range(POPULATION_SIZE)
  ]

#sum chosen number
def sum(chromosome):
  sum_num = 0
  chosen_number = []
  for i in range(CHROMOSOME_SIZE):
    if chromosome[i] == 1:
      sum_num += NUMBERS[i]
      chosen_number.append(NUMBERS[i])
  return sum_num, chosen_number

#fitness
def fitness(chromosome):
  sum_num, chosen_number = sum(chromosome)
  return abs(sum_num - TARGET_NUMBER)

#roulette wheel selection
def selection(population):
  scores = [
    fitness(chr)+1 for chr in population
  ]
  scores = [1/s for s in scores]
  return random.choices(
    population,
    weights=scores,
    k = 2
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
      mutated_chr.append(1 if gene == 0 else 0)
    else:
      mutated_chr.append(gene)
  return mutated_chr

#main genetic algorithm
def main_genetic_algorithm():
  population = create_population()
  for generation in range(GENERATION):
    best = min(
      population,
      key=lambda chr : fitness(chr)
    )
    sum_num, chosen_number = sum(best)
    print(f"Generation {generation+1} Chromosome: {best} sum: {sum_num} fitness: {fitness(best)}")
    new_population = [best]
    while len(new_population) < POPULATION_SIZE:
      p1, p2   = selection(population)
      ch1, ch2 = crossover(p1, p2)
      ch1 = mutation(ch1)
      ch2 = mutation(ch2)
      new_population.extend([ch1, ch2])
    population = new_population[:POPULATION_SIZE]
  best = min(
    population,
    key=lambda chr: fitness(chr)
  )
  sum_num, chosen_number = sum(best)
  print("\nGiven numbers:",NUMBERS)
  print("Chromosome:", best)
  print(f"Target: {TARGET_NUMBER} , Subset: {chosen_number} , Sum: {sum_num}")
  print("fitness:", fitness(best))

main_genetic_algorithm()