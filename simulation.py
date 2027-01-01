"""creating characters"""

import random
import matplotlib.pyplot as plt


class Creature:
     def __init__(self, strategy, food):
          self.strategy = strategy
          self.food = food

     def __repr__(self):
          return f"{self.strategy}"


def get_characters():
     characters = []
     for i in range(50):
          if i >= 45:
               hawk = Creature("hawk", 0)
               characters.append(hawk)
          else:
               dove = Creature("dove", 0)
               characters.append(dove)
     random.shuffle(characters)
     return characters

def get_spots():
     spots = []
     for _ in range(60):
          spot = []
          spots.append(spot)
     return spot, spots

def assign_spots(characters, spots, spot):
     for character in characters:
          spot = random.choice(spots)
          spot.append(character)

def get_food(spots):
          for spot in spots:
               if len(spot) == 1:
                    spot[0].food = 2
               elif len(spot) >= 2:
                    first = spot[0]
                    second = spot[1]
                    if first.strategy == "dove" and second.strategy == "dove":
                         first.food = 1 
                         second.food = 1
                    elif first.strategy == "hawk" and second.strategy == "hawk":
                         pass
                    elif first.strategy == "hawk" or second.strategy == "hawk":
                         if first.strategy == "hawk":
                              first.food = 1.5
                              second.food = 0.5
                         elif second.strategy == "hawk":
                              first.food = 0.5
                              second.food = 1.5

def get_next_characters(characters):
          next_characters = []
          for character in characters:
               if character.food == 0.5:
                    chance = random.random()
                    if chance >= 0.5:
                         next_characters.append(Creature(character.strategy, 0))
               elif character.food == 1:
                    next_characters.append(Creature(character.strategy, 0))
               elif character.food == 1.5:
                    next_characters.append(Creature(character.strategy, 0))
                    chance = random.random()
                    if chance >= 0.5:
                         next_characters.append(Creature(character.strategy, 0))
               elif character.food == 2:
                         next_characters.append(Creature(character.strategy, 0))
                         next_characters.append(Creature(character.strategy, 0))
          return next_characters

def get_numbers(characters):
     hawks = 0
     doves = 0
     for character in characters:
          if character.strategy == "hawk":
               hawks += 1
          else:
               doves += 1
     return hawks, doves


def main():
     characters = get_characters()
     days = []
     hawks_count = []
     doves_count = []
     for day in range(30):
          random.shuffle(characters)
          spot, spots  = get_spots()
          assign_spots(characters, spots, spot)
          get_food(spots)
          next_characters = get_next_characters(characters)
          characters = next_characters
          hawks, doves = get_numbers(characters)
          days.append(day + 1)
          hawks_count.append(hawks)
          doves_count.append(doves)

     plt.plot(days, hawks_count, label="Hawks")
     plt.plot(days, doves_count, label="Doves")
     plt.xlabel("Day")
     plt.ylabel("Population")
     plt.title("Hawk and Dove Population")
     plt.legend()
     plt.savefig("population.png")


if __name__ == "__main__":
        main()