'''Maximum alternation, Evolve a 16-bit string with as many positions as possible where a bit differs from the one next to it. Fitness is the number of changes between neighbours.,Neighbour-based fitness'''

import random

POPULATION_SIZE = 100
CHROMOSOME_SIZE = 16
GENERATION = 500
MUTATION_RATE = 0.01

def init_population():
  return [
    ''.join(random.choices("01", k= CHROMOSOME_SIZE)) for _ in range(POPULATION_SIZE)
  ]

def decode(chromosome):
  return int(chromosome, 2)

'''This fitness is correct when the exercise ask for the alternative number and prefer larger number. However, the just want the maximum alternative, larger number isn't required here'''
# def fitness(chromosome):
#   gene = chromosome[0]
#   score= 0
#   for i in range(1, CHROMOSOME_SIZE):
#     if gene == chromosome[i]:
#       score -= 1
#     else:
#       score += 1
#     gene = chromosome[i]
#   return 100000*score + (decode(chromosome) - 65535)

def fitness(chromosome):
  return sum(
    chromosome[i] != chromosome[i - 1]
    for i in range(1, CHROMOSOME_SIZE)
  )

def tournament_selection(population):
  chosen_indice = random.sample(range(len(population)), 3)
  best_index = chosen_indice[0]
  best_score = fitness(population[best_index])
  for i in chosen_indice[1:]:
    score = fitness(population[i])
    if score > best_score:
      best_score = score
      best_index = i
  return population[best_index]

def crossover(p1, p2):
  point = random.randint(1, CHROMOSOME_SIZE -1)
  ch1   = p1[:point] + p2[point:]
  ch2   = p2[:point] + p1[point:]
  return ch1, ch2

def mutation(chromosome):
  mutated_chr = ""
  for gene in chromosome:
    if random.random() < MUTATION_RATE:
      mutated_chr += '0' if gene == '1' else '1'
    else:
      mutated_chr += gene
  return mutated_chr

def main_genetic_algorithm():
  population = init_population()
  for round in range(GENERATION):
    best = max(
      population,
      key=lambda chr: fitness(chr)
    )
    print(f"Generation {round+1} chrosome = {best} fitness = {fitness(best)}")
    new_population = [best]
    while len(new_population) < POPULATION_SIZE:
      p1 = tournament_selection(population)
      p2 = tournament_selection(population)
      ch1, ch2 = crossover(p1, p2)
      ch1= mutation(ch1)
      ch2= mutation(ch2)
      new_population.extend([ch1, ch2])
    population = new_population[:POPULATION_SIZE]
  best = max(
    population,
    key=lambda chr: fitness(chr)
  )
  print("\nChromosome:",best)
  print("Number:",decode(best))
  print("Fitness:",fitness(best))

main_genetic_algorithm()