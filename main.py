from dice import roll_dice
from quotes import get_motivational_quote
from greetings import greet_user


def show_menu():
  print("==MY FIRST PYTHON TOOLKIT==")
  print("1. Roll a dice")
  print("2. Get a motivational quote.")
  print("3. Greet")
  print("4. Exit")

def main():
  while True:
    show_menu()
    choice = int(input("Enter your choice: "))

    if choice == 1:
      sides = int(input("Enter the sides: "))
      print(roll_dice(sides))

    elif choice == 2:
      print(get_motivational_quote())

    elif choice == 3:
      name = input("Enter your name: ")
      greet_user(name)

    elif choice == 4:
      print("Goodbye")
      break

    else:
      print("Invalid Input!")

main()