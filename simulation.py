"""creating characters"""

import random

class Hawk:
    def __init__(self):
         pass
        

class Dove:
    def __init__(self):
         pass
          

def main():
     characters = []
     food_spots = list(range(60))
     chosen_food_spots = {}
     for _ in range(5):
          hawk = Hawk()
          characters.append(hawk)
     for _ in range(45):
          dove = Dove()
          characters.append(dove)
     for character in characters:
          chosen_food_spots[character] = random.choice(food_spots)

     print(chosen_food_spots)
          

     

if __name__ == "__main__":
        main()

    

        