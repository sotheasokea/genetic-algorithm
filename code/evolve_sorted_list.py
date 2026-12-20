'''Evolve a sorted list,"Evolve a list of 10 digits (0 to 9) in which each digit is larger than the one before it.'''

import random

NUMBER_BITS = 4
POPULATION_SIZE = 100
CHROMOSOME_SIZE = 10*NUMBER_BITS
MUTATION_RATE = 0.05
GENERATION = 5000

#initial population
def init_population():
  return [
    ''.join(random.choices("01", k=CHROMOSOME_SIZE)) for _ in range(POPULATION_SIZE)
  ]

#decode
def decode(chromosome):
  i = 0
  num_list = []
  while i < CHROMOSOME_SIZE:
    num_list.append(int(str(chromosome[i:NUMBER_BITS+i]), 2))
    i += 4
  return num_list

#fitness
def fitness(chromosome):
  num_list = decode(chromosome)
  score = 0
  max = num_list[0]
  for i in range(1, len(num_list)):
    if max < num_list[i]:
      score += 1
      max = num_list[i]
    else:
      score -= 1
  for num in num_list:
    if num > 9:
      score -= num
  return score

#tournament selection
def tournament_selection(population):
  
  chosen_indices = random.sample(range(len(population)), 5)
  best_index = chosen_indices[0]
  best_score = fitness(population[best_index])
  for i in chosen_indices[1:]:
    score = fitness(population[i])
    if score > best_score:
      best_index = i
      best_score = score
  return population[best_index]

#roulette wheel selection
def roulette_wheel_selection(population):
  scores = [
    fitness(chr) for chr in population
  ]
  minimun = min(scores)
  weights = [
    s - minimun + 1 for s in scores
  ]
  return random.choices(
    population,
    weights=weights,
    k = 2
  )

#single-point crossover
def crossover(p1, p2):
  point = random.randint(1, CHROMOSOME_SIZE//4 -1)*4
  ch1   = p1[:point] + p2[point:]
  ch2   = p2[:point] + p1[point:]
  return ch1, ch2

#mutation
def mutation(chromosome):
  mutation = ""
  for gene in chromosome:
    if random.random() < MUTATION_RATE:
      mutation += '0' if gene == '1' else '1'
    else:
      mutation += gene
  return mutation

#main_genetic_algorithm
def main_genetic_algorithm():
  population = init_population()
  for generation in range(GENERATION):
    best = max(
      population,
      key=lambda chr: fitness(chr)
    )
    print(f"Generation-{generation+1} list: {decode(best)} fitness: {fitness(best)}")
    new_population = [best]
    while len(new_population) < POPULATION_SIZE:
      p1 = tournament_selection(population)
      p2 = tournament_selection(population)
      # p1, p2 = roulette_wheel_selection(population)
      ch1, ch2 = crossover(p1, p2)
      ch1= mutation(ch1)
      ch2= mutation(ch2)
      new_population.extend([ch1, ch2])
    population = new_population[:POPULATION_SIZE]
  best = max(
    population,
    key=lambda chr : fitness(chr)
  )
  print(f"\nlist: {decode(best)}\nfitness: {fitness(best)}")

main_genetic_algorithm()