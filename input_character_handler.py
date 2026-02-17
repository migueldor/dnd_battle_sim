from ui import *
from character import Character

def input_character_handler():
    #in theory this function should initialize a character from the data given
    print("Enter your character's name:")
    character_name = input(">")
    print("Enter maximum hit points:")
    max_hp = input(">")
    print("Enter current hit points:")
    current_hp = input(">")
    character = Character(character_name, max_hp, current_hp)
    if character_name == "back":
        return "back"
    print(f"Character: {character.name}")
    print(f"Maximum hit points: {character.max_hp}")
    print(f"Current hit points: {character.max_hp}")