'''
Find integers a, b and c between 1 and 31 so that a^2 + b^2 = c^2
'''
import random

POPULATION_SIZE = 30
CHROMOSOME_SIZE = 15
MUTATION_RATE = 0.2 # try more with mutation, for this ex. lower less optimal answer
GENERATION = 300

#initial population
def init_population():
  population = [
    ''.join(random.choices('01', k=CHROMOSOME_SIZE)) for _ in range (POPULATION_SIZE)
  ]
  return population
# decode from binary to decimal
def decode(chromosome):
  a = int(chromosome[:5], 2)
  b = int(chromosome[5:10], 2)
  c = int(chromosome[10:], 2)
  return a, b, c

#fitness function
def fitness(chromosome):
  a, b, c = decode(chromosome)
  if a == 0 or b == 0 or c == 0 or c < b or c < a:
    return 10**6
  distance = abs(a**2 + b**2 - c**2)
  return distance

#Roulette Wheel Selection
def selection(population):
  fitness_value = [
    fitness(chr) for chr in population
  ]
  fitness_value_inv = [ 1/ (1+f) for f in fitness_value]
  return random.choices(
    population,
    weights=fitness_value_inv,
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
  mutation = ''
  for gene in chromosome:
    if random.random() < MUTATION_RATE:
      mutation += '0' if gene == '1' else '1'
    else:
      mutation += gene
  return mutation

#Main GA
def main_ga():
  population = init_population()
  for generation in range(GENERATION):
    best = min(
      population,
      key=lambda chr: fitness(chr)
    )
    print(f"Generation {generation} a,b,c = {decode(best)} fitness = {fitness(best)}")
    if fitness(best) == 0:
      break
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
  print("------------ Answer ---------------")
  print(f"Chromosome: {best}\na,b,c = {decode(best)}\nfitness = {fitness(best)}")
    
main_ga()