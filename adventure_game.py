# Course-End Project - Building a Python Adventure Game with GitHub Copilot
# A simple text based adventure game where the player looks for a hidden treasure

# this function handles the forest path
def forest_path(name):
    print()
    print("You walk into a dark forest. The trees are tall and it is very quiet.")
    print("After some time you reach a river.")
    print("Do you want to follow the river or climb a tree to look around?")
    choice = input("Type 'river' or 'tree': ").lower()

    if choice == "river":
        print()
        print("You follow the river and it leads you to a small waterfall.")
        print("Behind the waterfall you find the hidden treasure!")
        print("Congratulations " + name + ", you won the game!")
        return True
    elif choice == "tree":
        print()
        print("You climb the tree but the branch breaks and you fall down.")
        print("You got hurt and cannot continue the journey.")
        print("Game over " + name + ".")
        return False
    else:
        print("That was not a valid choice so you got lost in the forest.")
        print("Game over " + name + ".")
        return False


# this function handles the cave path
def cave_path(name):
    print()
    print("You enter a mysterious cave. It is very dark inside.")
    print("Do you want to light a torch or proceed in the dark?")
    choice = input("Type 'torch' or 'dark': ").lower()

    if choice == "torch":
        print()
        print("You light a torch and can now see clearly.")
        print("You find a path that leads to a room full of gold. The treasure is yours!")
        print("Congratulations " + name + ", you won the game!")
        return True
    elif choice == "dark":
        print()
        print("You try to walk in the dark but you fall into a deep hole.")
        print("You could not find a way out.")
        print("Game over " + name + ".")
        return False
    else:
        print("That was not a valid choice so you stumbled in the dark.")
        print("Game over " + name + ".")
        return False


# this function starts the game and asks for the first choice
def start_game(name):
    print()
    print("Hello " + name + "! Your quest is to find the legendary treasure.")
    print("You are standing at a crossroad.")
    print("There is a dark forest on one side and a mysterious cave on the other.")
    choice = input("Where do you want to go? Type 'forest' or 'cave': ").lower()

    if choice == "forest":
        result = forest_path(name)
    elif choice == "cave":
        result = cave_path(name)
    else:
        print("You stood there confused and night fell. Game over.")
        result = False

    return result


# main part of the program
print("=================================")
print("   WELCOME TO THE TREASURE QUEST  ")
print("=================================")

player_name = input("Enter your name explorer: ")

# the game runs in a loop so the player can restart after losing
playing = True
while playing:
    won = start_game(player_name)

    if won == True:
        print()
        print("Thanks for playing the game!")
        playing = False
    else:
        again = input("Do you want to play again? (yes/no): ").lower()
        if again == "yes":
            print()
            print("Restarting the adventure...")
        else:
            print()
            print("Okay, thanks for playing. Goodbye!")
            playing = False
