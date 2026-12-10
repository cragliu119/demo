import requests

def get_pokemon_info(name):
    url = f"https://pokeapi.co{name.lower()}"
    response = requests.get(url)
    
    if response.status_code == 200:
        data = response.json()
        types = [t["type"]["name"] for t in data["types"]]
        print(f"Name: {data['name'].capitalize()}")
        print(f"ID: #{data['id']}")
        print(f"Type(s): {', '.join(types)}")
    else:
        print("Pokémon not found.")

get_pokemon_info("pikachu")