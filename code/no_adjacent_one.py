'''
Evolve a 12-bit string with as many 1s as possible, but with no two 1s next to each other
'''
import random

POPULATION_SIZE = 10
CHROMOSOME_SIZE = 12
GENERATION = 100
MUTATION_RATE = 0.1

#INITIAL POPULATION
def init_population():
  population = [
    ''.join(random.choices("01", k=CHROMOSOME_SIZE)) for _ in range(POPULATION_SIZE) 
  ]
  return population

#FITNESS FUNCTION
def fitness(chromosome):
  consective_1 = sum(
    1 for i in range(len(chromosome)-1) if chromosome[i] == '1' and chromosome[i+1] == '1'
  )
  n = chromosome.count("1")
  score = n - 2*consective_1
  cost  = CHROMOSOME_SIZE//2 - score
  return cost

#ROULETTE WHEEL SELECTION
def selection(population):
  fitness_value = [
    fitness(chr) for chr in population
  ]
  fitness_value_inv = [ 1/(f+1) for f in fitness_value]
  return random.choices(
    population,
    weights=fitness_value_inv,
    k = 2
  )

#SINGLE-POINT CROSSOVER
def crossover(p1, p2):
  point = random.randint(1, CHROMOSOME_SIZE-1)
  ch1 = p1[:point] + p2[point:]
  ch2 = p2[:point] + p1[point:]
  return ch1, ch2

#MUTATION RATE
def mutation(chromosome):
  mutation = ""
  for gene in chromosome:
    if random.random() < MUTATION_RATE:
      mutation += '1' if gene == '0' else '0'
    else:
      mutation += gene
  return mutation

#MAIN GENETIC ALGORITHM
def main_genetic_algorithm():
  population = init_population()
  for generation in range(GENERATION):
    best = min(
      population,
      key=lambda chr: fitness(chr)
    )
    print(f"Generation {generation+1} chromosome={best} fitness = {fitness(best)}")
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
  print(f"Chromosome: {best}\nfitness = {fitness(best)}")

main_genetic_algorithm()