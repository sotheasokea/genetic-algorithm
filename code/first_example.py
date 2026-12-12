'''
implement a Genetic Algorithm (GA) in Python to find the maximum value of: f(x)=3x^2 ; 0<= x <= 31
'''
import random

#Gentic Algorithm parameters
POPULATION_SIZE = 6
CHROMOSOME_LENGTH = 5 # range of x
GENERATIONS = 10
MUTATION_RATE = 0.02

#objective function
def fitness(x):
  return 3* x**2

#convert binary chromosome to decimal
def decode(chromosome):
  return int(chromosome, 2)

#generate initial poppulation
def create_population():
  # population = []
  # for i in range(POPULATION_SIZE):
  #     chromosome = ""
  #     for j in range(CHROMOSOME_LENGTH):
  #         chromosome += random.choice('01')
  #     population.append(chromosome)
  population = [
        '00000',
        '00001',
        '00010',
        '00011',
        '00100',
        '00101'
  ]
  return population

#Roulette Wheel Selection
def selection(population):
  fitness_values = [
    fitness(decode(ch)) for ch in population
  ]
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
  mutated = ''
  for bit in chromosome:
    if random.random() < MUTATION_RATE:
      mutated += '1' if bit == '0' else '0'
    else:
      mutated += bit
  return mutated

#Main Genetic Algorithm
def genetic_algorithm():
  population = create_population()

  for generation in range(GENERATIONS):
    #find best solution
    best = max(
      population,
      key = lambda ch: fitness(decode(ch))
    )

    # x = decode(best)

    # print(
    #   f"Generation {generation+1} "
    #   f"x = {x}, f(x) = {fitness(x)}"
    # )

    new_population = [best] # Elitism

    while len(new_population) < POPULATION_SIZE:
      parent1, parent2 = selection(population)

      child1, child2 = crossover(parent1, parent2)

      child1 = mutation(child1)
      child2 = mutation(child2)

      new_population.extend([child1, child2])

    population = new_population[:POPULATION_SIZE]
    best = max(population, key = lambda ch: fitness(decode(ch)))
    x = decode(best)
    
    print(
      f"Generation {generation+1} "
      f"x = {x}, f(x) = {fitness(x)}"
    )
  best = max(population, key = lambda ch: fitness(decode(ch)))
  
  print("\nBest Solution:")
  print("Chromosome:", best)
  print("x:", decode(best))
  print("Maximum fitnest:", fitness(decode(best)))

genetic_algorithm()