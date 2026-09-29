from game_log import ControlSystem
from player import Player


controls = ControlSystem()
player = Player(controls)


print("=== Initial controls ===")
controls.show_controls()


print("\n=== Press RIGHT ===")
player.press("RIGHT")


print("\n=== Population changes ===")

controls.update_population(123456781)
controls.update_population(123456782)

controls.show_controls()


print("\n=== Press RIGHT again ===")
player.press("RIGHT")