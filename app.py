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
    apple=input("What pokemon are you looking for? ")
    found=False
    for pokemon in data:
        if apple.title() in pokemon['name'][lang]:
            print(pokemon["name"]["english"])
            found=True
    if not found:
        print(f"There is no such type you stinky")
yo()

moves = open("./moves.json", encoding="utf8")
bleh = json.load(moves)
types = None
def oooo():
    poopoo = input("What pokemon do you wanna see the moves of? ")
    for pokemon in data:
        if poopoo.lower() == pokemon['name'][lang].lower():
            types = pokemon['type']
    for move in bleh:
            for type in types:
                if type in move['type']:
                    print(move['ename'])
oooo()


# Create a function that will take the data from the JSON file and you will iterate through the list of pokemon and print each pokemons name.

# Develop a function that creates a new list of pokemon based on the type the user searched for. If no pokemon was found of that type inform the user

#Based on user input, show all moves that a pokemon could learn based on their type. For example, if Charizard is fire/fyling, show all fire and flying moves. HINT import the moves.json file too!

#pokemon["name"][lang]
