# Import required modules
import random

# Define roll_dice(sides) that rolls the given sided-dice using
# random module. Default sides parameter to 6.
def roll_dice(sides):
  return(random.randint(1, sides))


if __name__ == '__main__':
  print("You chose 6 (default).")
  random.randint(1, 6)