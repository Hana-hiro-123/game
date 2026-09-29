from game_log import ControlSystem
from player import Player
from level_manager import LevelManager
from game_state import GameState
from population_manager import PopulationManager
from environment import Environment


class Game:
    def __init__(self):
        # Main systems
        self.control_system = ControlSystem()
        self.player = Player(self.control_system)
        self.level_manager = LevelManager()
        self.population_manager = PopulationManager()
        self.environment = Environment()

        # Game state
        self.game_state = GameState(
            self.player,
            self.control_system,
            self.level_manager
        )

    def update_population(self, population):
        self.population_manager.update_population(population)
        self.control_system.update_population(population)

    def press_button(self, button):
        self.player.press(button)

    def complete_level(self):
        self.game_state.complete_level()

    def next_level(self):
        moved = self.game_state.next_level()

        if moved:
            self.player.x = 0
            self.player.y = 0

        return moved

    def get_current_environment(self):
        stage = self.level_manager.get_current_stage()

        return self.environment.get_environment(stage)

    def get_state(self):
        state = self.game_state.get_state()

        state["environment"] = self.level_manager.get_current_stage()

        return state

    def show_controls(self):
        self.control_system.show_controls()