import json
## Open the JSON file of pokemon data
pokedex = open("./pokedex.json", encoding="utf8")
## create variable "data" that represents the enitre pokedex list
data = json.load(pokedex)

for pokemon in data:
    print (pokemon ["name"])
lang = input("What language would you like to use? ").lower()

def type():
    type=input("what pokemon type are you looking for? ")
    found = False
    for pokemon in data:
        if type.title() in pokemon["type"]:
            print(pokemon["name"][lang])
            found = True
        elif found == False:
            print (f"this {type} type doesn't exist")
type()

def yo():
    yo=input("What pokemon are you looking for? ")
    found=False
    for pokemon in data:
        if yo in [pokemon_type.lower() for pokemon_type in pokemon["type"]]:
            print(pokemon["name"]["english"])
            found=True
    if not found:
        print(f"There is no such type you stinky")
yo()

moves = open("./moves.json", encoding="utf8")
bleh = json.load(moves)
def oooo():
    poopoo = input("What pokemon moves do you wanna see? ")
    for pokemon in bleh:
        if poopoo.lower() in pokemon["name"]["english"].lower():
            for moves in bleh:
                if moves['type'] in pokemon["type"]:
                    print(moves["ename"])
            break
oooo()

# x = 
# def found():
#     for pokemon in data:
#         for x in pokemon['name']:
#             print['pokemon']

# Create a function that will take the data from the JSON file and you will iterate through the list of pokemon and print each pokemons name.

# Develop a function that creates a new list of pokemon based on the type the user searched for. If no pokemon was found of that type inform the user

#Develop a function to find all pokemon matching the name the user searched for. Ex. if "Char" return Charmander, Charmeleon and Charizard. Make the user aware if no pokemon was found. 


#Based on user input, show all moves that a pokemon could learn based on their type. For example, if Charizard is fire/fyling, show all fire and flying moves. HINT import the moves.json file too!

#pokemon["name"][lang]