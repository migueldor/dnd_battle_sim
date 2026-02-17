import sys
from ui import *
import readline
from input_character_handler import *


def main():
    while True:
        print("Welcome to the dnd battle simulator")
        cmd = input(">")
        if cmd == "add character":
            divisor()
            character = input_character_handler()
            divisor()
            main()
            if character == "back":
                main()
            continue
        if cmd == "load party":
            divisor()
            print("working on this functionality")
            divisor()
            main()
        if cmd == "party status":
            divisor()
            print("working on this functionality")
            divisor()
            main()
        if cmd == "exit":
            readline.clear_history()
            sys.exit(0)
        else:
            print("not implemented yet")
            divisor()
            continue

main()