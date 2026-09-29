from game import Game


game = Game()

print("=== GAME START ===")

print("\nCurrent stage:")
print(game.level_manager.get_current_stage())

print("\nCurrent environment:")
print(game.get_current_environment())

print("\n=== CONTROLS ===")
game.show_controls()

print("\n=== PLAYER MOVEMENT ===")
game.press_button("RIGHT")

print("\n=== POPULATION CHANGE ===")
game.update_population(8123456781)
game.update_population(8123456782)

print("\n=== CONTROLS AFTER ROTATION ===")
game.show_controls()

print("\n=== PLAYER MOVEMENT AFTER ROTATION ===")
game.press_button("RIGHT")

print("\n=== COMPLETE LEVEL ===")
game.complete_level()

print("\n=== NEXT LEVEL ===")
game.next_level()

print("\nCurrent stage:")
print(game.level_manager.get_current_stage())

print("Current sublevel:")
print(game.level_manager.get_current_sublevel())

print("\nCurrent environment:")
print(game.get_current_environment())