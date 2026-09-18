from game_log import ControlSystem


controls = ControlSystem()

print("Initial controls:")
controls.show_controls()

print("\nPopulation increases...")
controls.update_population(100)

print("\nPopulation increases again...")
controls.update_population(101)

controls.show_controls()

print("\nPopulation decreases...")
controls.update_population(100)

controls.show_controls()