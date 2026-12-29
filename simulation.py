"""creating characters"""

import random

class Hawk:
    def __init__(self, food):
         self.food = food
         

    def __repr__(self):
        return "Hawk"

class Dove:
    def __init__(self, food):
         self.food = food

    def __repr__(self):
        return "Dove"

def main():
     characters = []
     for i in range(5):
          hawk = Hawk(0)
          characters.append(hawk)
     for i in range(45):
          dove = Dove(0)
          characters.append(dove)

     for day in range(30):
          spots = []
          for _ in range(60):
               spot = []
               spots.append(spot)

          random.shuffle(characters)

          for character in characters:
               spot = random.choice(spots)
               spot.append(character)

          for spot in spots:
               if len(spot) == 1:
                    spot[0].food = 2
               elif len(spot) >= 2:
                    first = spot[0]
                    second = spot[1]
                    if isinstance(first, Dove) and isinstance(second, Dove):
                         first.food = 1 
                         second.food = 1
                    elif isinstance(first, Hawk) and isinstance(second, Hawk):
                         pass
                    elif isinstance(first, Hawk) or isinstance(second, Hawk):
                         if isinstance(first, Hawk):
                              first.food = 1.5
                              second.food = 0.5
                         elif isinstance(second, Hawk):
                              first.food = 0.5
                              second.food = 1.5
          next_characters = []
          for character in characters:
               if character.food == 0.5:
                    chance = random.random()
                    if chance >= 0.5:
                         next_characters.append(type(character)(0))
               elif character.food == 1:
                    next_characters.append(type(character)(0))
               elif character.food == 1.5:
                    next_characters.append(type(character)(0))
                    chance = random.random()
                    if chance >= 0.5:
                         next_characters.append(type(character)(0))
               elif character.food == 2:
                         next_characters.append(type(character)(0))
                         next_characters.append(type(character)(0))
          characters = next_characters 
          hawks = 0
          doves = 0
          for character in characters:
               if isinstance(character, Hawk):
                    hawks += 1
               else:
                    doves += 1

          print(day + 1, hawks, doves)

          


if __name__ == "__main__":
        main()

    

        