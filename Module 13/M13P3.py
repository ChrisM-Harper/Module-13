# Christopher Monarrez M13P3

# Variables

# Dictionary for Players
players = {}

# Function for Printing the Dictionary
def print_player_display(players):
    print("Player name: ", "Batting AVG: ".rjust(10))
    print()

    for name in players:
        print(name, players[name].rjust(10))


# Calculations

# Read the List of 10 Players List
file = open("M13P3.txt", "r")

for line in file:
    name, average = line.split() # Checks and Splits the Names and Bat AVG from the Lines Within the Doc
    players[name] = average

file.close()


# Display
print_player_display(players)