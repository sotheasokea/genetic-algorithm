'''
Evolve a random string of letters until it matches a target word such as GENETIC
'''
import random

TARGET_WORD = input("Enter a word: ") #"GENETIC"
BITS_PER_CHAR = 7
POPULATION_SIZE = 100
CHROMOSOME_SIZE = BITS_PER_CHAR*len(TARGET_WORD)
GENERATION = 1000 #if len(TARGET_WORD) < 10 else 10000
MUTATION_RATE = 0.01

#INITIAL POPULATION
def create_population():
  population = [
    "".join(random.choices("01", k=CHROMOSOME_SIZE)) for _ in range(POPULATION_SIZE)
  ]
  return population

#DECODE
def decode(chromosome):
  str = ""
  cnt = 7
  while cnt <= CHROMOSOME_SIZE:
    str += chr(int(chromosome[cnt-7:cnt], 2))
    cnt =cnt+ 7
  return str

#FITNESS FUNCTION
def fitness(chromosome):
  score = 0
  str = decode(chromosome)
  for i in range(len(TARGET_WORD)):
    if str[i] == TARGET_WORD[i]:
      score += 1
  return score

#ROULETTE WHEEL SELECTION
def selection(population):
  fitness_value = [
    fitness(chr)+1 for chr in population
  ]
  return random.choices(
    population,
    weights=fitness_value,
    k=2
  )

#SINGLE-POINT CROSSOVER
def crossover(parent1, parent2):
  point = random.randint(1, len(TARGET_WORD))*7
  ch1 = parent1[:point] + parent2[point:]
  ch2 = parent2[:point] + parent1[point:]

  return ch1, ch2

#MUTATION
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
  population = create_population()
  for generation in range(GENERATION):
    best = max(
      population,
      key=lambda chr: fitness(chr)
    )
    print(f"Generation {generation+1} chromosome={best} word={decode(best)} fitness={fitness(best)}")
    if fitness(best) == len(TARGET_WORD):
      break
    new_population = [best]
    while len(new_population) < POPULATION_SIZE:
      parent1, parent2 = selection(population)
      child1, child2   = crossover(parent1, parent2)
      child1 = mutation(child1)
      child2 = mutation(child2)

      new_population.extend([child1, child2])
    population = new_population[:POPULATION_SIZE]
  best = max(
    population,
    key=lambda chr: fitness(chr)
  )

  print("--------------- Answer ------------------")
  print("Chromosome:",best)
  print("target word:", TARGET_WORD)
  print("Generate Word:",decode(best))
  print("Fitness:",fitness(best))

main_genetic_algorithm()