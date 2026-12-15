'''Make exactly 63 cents using coins of 1, 5, 10 and 25 cents, with as few coins as possible. Use 3 bits for the count of each coin (0 to 7). Fitness combines the error from 63 and the number of coins.","Integer counts, two goals in one fitness'''

import random

COIN_BIT = 3
POPULATION_SIZE = 50
GENERATION = 500
CHROMOSOME_SIZE = 4*COIN_BIT
MUTATION_RATE = 0.05

#initial population
def create_population():
  population = [
    ''.join(random.choices("01", k=CHROMOSOME_SIZE)) for _ in range(POPULATION_SIZE)
  ]
  return population

#total coin
def total(chromosome):
  c1, c5, c10, c25 = decode(chromosome)
  total_coin  = c1 + c5 + c10 + c25
  total_value = 1*c1 + 5*c5 + 10*c10 + 25*c25
  return total_coin, total_value

#decode
def decode(chromosome):
  c1 = int(chromosome[:3], 2)
  c5 = int(chromosome[3:6], 2)
  c10= int(chromosome[6:9], 2)
  c25= int(chromosome[9:12], 2)
  return c1, c5, c10, c25

#fitness
def fitness(chromosome):
  c1, c5, c10, c25 = decode(chromosome)
  total_coin, total_value = total(chromosome)
  error = abs(total_value - 63)
  return error*100 + total_coin

#roulette wheel selection
def selection(population):
  fit_vals = [
    1 / (fitness(chr)+1) for chr in population
  ]
  return random.choices(
    population,
    weights=fit_vals,
    k=2
  )

#single-point crossover
def crossover(p1, p2):
  point = random.randint(1, 4)*COIN_BIT
  ch1 = p1[:point] + p2[point:]
  ch2 = p2[:point] + p1[point:]
  return ch1, ch2

#mutation
def mutation(chromosome):
  mutate = ""
  for gene in chromosome:
    if random.random() < MUTATION_RATE:
      mutate += "1" if gene=='0' else '0'
    else:
      mutate += gene
  return mutate

#main genetic algorithm
def main_genetic_algorithm():
  population = create_population()
  for generation in range(GENERATION):
    best = min(
      population,
      key=lambda chr: fitness(chr)
    )
    print(f"Generation {generation+1} chromosome:{best} fitness:{fitness(best)}")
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
  print("Chromosome:", best)
  print("coin1, coin5, coin10, coin25:",decode(best))
  print(f"total_coin, total_value: {total(best)}")
  print("fitness:",fitness(best))

main_genetic_algorithm()