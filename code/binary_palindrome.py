'''Evolve a 12-bit string that reads the same forwards and backwards and contains exactly 6 ones. Design a fitness with a penalty for each broken rule.'''
import random

POPULATION_SIZE = 50
CHROMOSOME_SIZE = 12
GENERATION = 200
MUTATION_RATE = 0.05

#initial population
def create_population():
  return [
    ''.join(random.choices("01", k=CHROMOSOME_SIZE)) for _ in range(POPULATION_SIZE)
  ]

#fitness function
def fitness(chromosome):
  front = chromosome[:6]
  back  = chromosome[6:]
  score = 0
  for i in range(6):
    if front[i] == back[5-i]:
      score += 1
    else:
      score -= 1
  if front.count('1') <= 3:
    score += front.count('1')
  else:
    score -= front.count('1') -3
  if back.count('1')  <= 3:
    score += back.count('1')
  else:
    score -= back.count('1') -3
  if front.count('1') + back.count('1') <= 6:
    score += front.count('1') + back.count('1')
  else:
    score -= front.count('1') + back.count('1') -6
  return score

#roulette wheel selection
def selection(population):
  fitness_value = [
    fitness(chr)+1 for chr in population
  ]
  scores = [fitness(c) for c in population]
  low = min(scores)
  fitness_value = [s - low + 1 for s in scores]
  return random.choices(
    population,
    weights=fitness_value,
    k=2
  )

#single-point crossover
def crossover(p1, p2):
  point = random.randint(1, CHROMOSOME_SIZE-1)
  ch1 = p1[:point] + p2[point:]
  ch2 = p2[:point] + p1[point:]
  return ch1, ch2

#mutation
def mutation(chromosome):
  mutate = ""
  for gene in chromosome:
    if random.random() < MUTATION_RATE:
      mutate += '1' if gene == '0' else '0'
    else:
      mutate += gene
  return mutate

#main genetic algorithm
def main_genetic_algorithm():
  population = create_population()
  for generation in range(GENERATION):
    best = max(
      population,
      key=lambda chr: fitness(chr)
    )
    print(f"Generation_{generation+1} chromosome:{best} fitness:{fitness(best)}")
    new_population = [best]
    while len(new_population) < POPULATION_SIZE:
      p1, p2  = selection(population)
      ch1, ch2= crossover(p1, p2)
      ch1 = mutation(ch1)
      ch2 = mutation(ch2)
      new_population.extend([ch1, ch2])
    population = new_population[:POPULATION_SIZE]

  best = max(
    population,
    key=lambda chr: fitness(chr)
  )
  print(f"chromosome: {best}")
  print(f"{best[:6]}  {best[6:]}")
  for i in range(CHROMOSOME_SIZE // 2):
    if best[i] != best[-1 - i]:
        print("Not Binary Palindrome")
        return;
  print("Binary Palindrome")

main_genetic_algorithm()