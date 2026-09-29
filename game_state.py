class GameState:
    def __init__(self, player, control_system, level_manager):
        self.player = player
        self.control_system = control_system
        self.level_manager = level_manager

        self.game_over = False
        self.level_completed = False

    def get_state(self):
        stage = self.level_manager.get_current_stage()
        sublevel = self.level_manager.get_current_sublevel()

        return {
            "stage": stage,
            "sublevel": sublevel,
            "player_x": self.player.x,
            "player_y": self.player.y,
            "game_over": self.game_over,
            "level_completed": self.level_completed
        }

    def complete_level(self):
        self.level_completed = True

    def next_level(self):
        if not self.level_completed:
            return False

        moved = self.level_manager.next_sublevel()

        if moved:
            self.level_completed = False
            return True

        self.game_over = True
        return False