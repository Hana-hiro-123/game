from level_manager import LevelManager


levels = LevelManager()


print("=== Starting game ===")
print(levels.get_current_stage())
print("Sublevel:", levels.get_current_sublevel())


print("\n=== Next sublevel ===")
levels.next_sublevel()
print(levels.get_current_stage())
print("Sublevel:", levels.get_current_sublevel())


print("\n=== Next sublevel ===")
levels.next_sublevel()
print(levels.get_current_stage())
print("Sublevel:", levels.get_current_sublevel())


print("\n=== Next stage ===")
levels.next_sublevel()
print(levels.get_current_stage())
print("Sublevel:", levels.get_current_sublevel())
