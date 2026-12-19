'''Maximize f(x) = x·sin(x) on [0, 20] with a 10-bit chromosome mapped to a real number (not an integer).'''
import random
import math

POPULATION_SIZE = 50
CHROMOSOME_SIZE = 10
GENERATION = 100
MUTATION_RATE = 0.2

#initial population
def create_population():
  population = [
    ''.join(random.choices("01", k=CHROMOSOME_SIZE)) for _ in range(POPULATION_SIZE)
  ]
  return population

#decode binary to float
def decode(chromosome):
  num1= str(int(chromosome[:5], 2))
  num2= '.'+str(int(chromosome[5:], 2))
  num = num1 + num2
  return float(num)

#fitness
def fitness(chromosome):
  number = decode(chromosome)
  if number > 20:
    return 0
  return number*math.sin(number)
    

#roulette wheel selection
def selection(population):
  scores = [fitness(chromosome) for chromosome in population]
  minimum = min(scores)
  weights = [score - minimum + 1 for score in scores]
  return random.choices(
    population,
    weights=weights,
    k = 2
  )

#single-point crossover
def crossover(p1, p2):
  point = random.randint(1, CHROMOSOME_SIZE -1)
  ch1   = p1[:point] + p2[point:]
  ch2   = p2[:point] + p1[point:]
  return ch1, ch2

#mutation
def mutation(chromosome):
  mutated_chr = ""
  for gene in chromosome:
    if random.random() < MUTATION_RATE:
      mutated_chr += '0' if gene == '1' else '1'
    else:
      mutated_chr += gene
  return mutated_chr

#main genetic algorithm
def main_genetic_algorithm():
  population = create_population()
  for generation in range(GENERATION):
    best = max(
      population,
      key=lambda chr: fitness(chr)
    )
    print(f"Generation: {generation+1} chromosome: {best} x: {decode(best)} fitness: {fitness(best)}")
    new_population = [best]
    while len(new_population) < POPULATION_SIZE:
      p1, p2 = selection(population)
      ch1,ch2= crossover(p1, p2)
      ch1 = mutation(ch1)
      ch2 = mutation(ch2)
      new_population.extend([ch1, ch2])
    population = new_population[:POPULATION_SIZE]
  best = max(
    population,
    key=lambda chr: fitness(chr)
  )
  print("\nChromosome:",best)
  print("x:",decode(best))
  print("f(x)=xsinx = ", decode(best)*math.sin(decode(best)))
  print("fitness:", fitness(best))

main_genetic_algorithm()