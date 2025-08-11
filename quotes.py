# Import required functions
import random

# Define a list of quotes.

# Define get_motivational_quote that returns a random quote from quotes list
def get_motivational_quote():
  quotes = ["Believe in yourself!", "You are capable of amazing things.", "Don't watch the clock; do what it does. Keep going.", "The only way to do great work is to love what you do.", "Push yourself, because no one else is going to do it for you."]
  return random.choice(quotes)

# For testing
if __name__ == "__main__":
    # Call appropraite functions
    get_motivational_quote()