from game_log import ControlSystem
from player import Player
from level_manager import LevelManager
from game_state import GameState


controls = ControlSystem()
player = Player(controls)
levels = LevelManager()

game = GameState(
    player,
    controls,
    levels
)


print("=== Initial Game State ===")
print(game.get_state())


print("\n=== Player moves ===")
player.press("RIGHT")
print(game.get_state())


print("\n=== Complete level ===")
game.complete_level()
print(game.get_state())


print("\n=== Go to next level ===")
game.next_level()
print(game.get_state())


print("\n=== Current Stage ===")
print(levels.get_current_stage())

print("Current Sublevel:")
print(levels.get_current_sublevel())