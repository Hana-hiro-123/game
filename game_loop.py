from game import Game


def main():
    game = Game()

    print("=== CONTROL SHIFT ===")
    print("Type a button: UP, RIGHT, DOWN, LEFT")
    print("Type 'population' to change population")
    print("Type 'state' to see game state")
    print("Type 'controls' to see current controls")
    print("Type 'complete' to complete the level")
    print("Type 'next' to go to the next level")
    print("Type 'quit' to exit")

    while True:
        command = input("\n> ").strip().upper()

        if command == "QUIT":
            print("Game ended.")
            break

        elif command in ["UP", "RIGHT", "DOWN", "LEFT"]:
            game.press_button(command)

        elif command == "POPULATION":
            value = int(input("Enter population: "))
            game.update_population(value)
            print("Population updated.")

        elif command == "STATE":
            print(game.get_state())

        elif command == "CONTROLS":
            game.show_controls()

        elif command == "COMPLETE":
            game.complete_level()
            print("Level completed.")

        elif command == "NEXT":
            if game.next_level():
                print("Moved to the next level.")
            else:
                print("There are no more levels.")

        else:
            print("Unknown command.")


if __name__ == "__main__":
    main()