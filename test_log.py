from game_log import ControlSystem


controls = ControlSystem()


print("=== Initial state ===")
controls.show_controls()


print("\n=== Population: 123456781 ===")
controls.update_population(123456781)
controls.show_controls()


print("\n=== Population: 123456782 ===")
controls.update_population(123456782)
controls.show_controls()


print("\n=== Population: 123456781 ===")
controls.update_population(123456781)
controls.show_controls()


print("\n=== Population: 123456785 ===")
controls.update_population(123456785)
controls.show_controls()


print("\n=== Population: 123456789 ===")
controls.update_population(123456789)
controls.show_controls()


print("\n=== Population: 123456780 ===")
controls.update_population(123456780)
controls.show_controls()