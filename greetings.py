# Import required modules
import pyfiglet

# Define greet_user(name) that greets the user using pyfiglet
# to print greeting in a nice format.
def greet_user(name):
    hello = pyfiglet.figlet_format("Hello")
    greet = pyfiglet.figlet_format(name)
    print(hello, greet)
# For testing
if __name__ == "__main__":
    # Call the functions
    greet_user(name)