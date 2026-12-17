'''Find the largest number below 1000 whose digits add up to 15. Use a 10-bit chromosome and penalize numbers of 1000 or more or with the wrong digit sum.'''

import random

POPULATION_SIZE = 50
CHROMOSOME_SIZE = 10
GENERATION = 100
MUTATION_RATE = 0.1

#initial population
def create_population():
  return [
    ''.join(random.choices("01", k=CHROMOSOME_SIZE)) for _ in range(POPULATION_SIZE)
  ]

#decode
def decode(chromosome):
  return int(chromosome, 2)

def total_digit_sum(decimal):
  total = 0
  for chr in decimal:
    total += int(chr)
  return total

#fitness
def fitness(chromosome):
  decimal = decode(chromosome)
  str_decimal = str(decimal)
  total = total_digit_sum(str_decimal)
  distance = abs(total - 15)
  if total == 0 or decimal >= 1000:
    return 1000 + decimal
  
  return  1000*distance + (999 - decimal)

#roulette wheel selection
def selection(population):
  score = [
    fitness(chr)+1 for chr in population
  ]
  fitness_values = [1/s for s in score]
  return random.choices(
    population,
    weights=fitness_values,
    k=2
  )

#single-point crossover
def crossover(p1, p2):
  point = random.randint(1, CHROMOSOME_SIZE-1)
  ch1   = p1[:point] + p2[point:]
  ch2   = p2[:point] + p1[point:]
  return ch1, ch2

#mutation
def mutation(chromosome):
  mutated_chr = ""
  for gene in chromosome:
    if random.random() < MUTATION_RATE:
      mutated_chr += '1' if gene == '0' else '0'
    else:
      mutated_chr += gene
  return mutated_chr if fitness(mutated_chr) <= fitness(chromosome) else chromosome

#main genetic algorithm
def main_genetic_algorithm():
  population = create_population()
  for generation in range(GENERATION):
    best = min(
      population,
      key=lambda chr: fitness(chr)
    )
    print(f"Generation {generation} number: {decode(best)} fitness: {fitness(best)}")
    new_population = [best]
    while len(new_population) < POPULATION_SIZE:
      p1, p2 = selection(population)
      ch1,ch2= crossover(p1, p2)
      ch1 = mutation(ch1)
      ch2 = mutation(ch2)
      new_population.extend([ch1, ch2])
    population = new_population[:POPULATION_SIZE]
  best = min(
    population,
    key=lambda chr: fitness(chr)
  )
  print("Chromosome:", best)
  print("Number:",decode(best))
  print("Total Digit Sum:", total_digit_sum(str(decode(best))))
  print("Fitness:",fitness(best))

main_genetic_algorithm()