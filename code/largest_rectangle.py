'''
Choose integer width and height between 0 and 31 for a rectangle with perimeter at most 40, and maximize its area
-> 2(x+y) <= 40 --> x+y <= 20 and Max(x.y)
'''
import random

POPULATION_SIZE = 50
CHROMOSOME_SIZE = 10
GENERATION = 50
MUTATION_RATE = 0.05

#initial population
def create_population():
  population = [
    ''.join(random.choices("01", k=CHROMOSOME_SIZE)) for _ in range(POPULATION_SIZE)
  ]
  return population

#decode from binary to decimal
def decode(chromosome):
  x = int(chromosome[:5], 2)
  y = int(chromosome[5:], 2)
  return x, y

#fitness function
def fitness(chromosome):
  x, y = decode(chromosome)
  if x+y > 20:
    return 0
  else:
    return x * y

#Roulette Wheel Selection
def selection(population):
  fit_vals = [
    fitness(chr)+1 for chr in population 
  ]
  return random.choices(
    population,
    weights=fit_vals,
    k = 2
  )

#single-point crossover
def crossover(p1, p2):
  point = random.randint(1, CHROMOSOME_SIZE-1)
  ch1 = p1[:point] + p2[point:]
  ch2 = p2[:point] + p1[point:]
  return ch1, ch2

#mutation function
def mutation(chromosome):
  mutation = ""
  for gene in chromosome:
    if random.random() < MUTATION_RATE:
      mutation += '1' if gene == '0' else '0'
    else:
      mutation += gene
  return mutation

#main genetic algorithm
def main_genetic_algorithm():
  population = create_population()
  for generation in range(GENERATION):
    best = max(
      population,
      key=lambda chr: fitness(chr)
    )
    print(f"Generation {generation+1} chromosome: {best} x,y = {decode(best)} fitness={fitness(best)}")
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
  print("chromosome:",best)
  print("x,y:", decode(best))
  print("fitnest:", fitness(best))

main_genetic_algorithm()  