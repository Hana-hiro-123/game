class LevelManager:
    def __init__(self):
        self.stages = [
            {
                "name": "Mountain",
                "sublevels": [1, 2, 3]
            },
            {
                "name": "Ocean",
                "sublevels": [1, 2, 3]
            },
            {
                "name": "Volcano",
                "sublevels": [1, 2, 3]
            },
            {
                "name": "Earth",
                "sublevels": [1, 2, 3]
            },
            {
                "name": "Sky",
                "sublevels": [1, 2, 3]
            },
            {
                "name": "Space",
                "sublevels": [1, 2, 3]
            }
        ]

        self.current_stage = 0
        self.current_sublevel = 0

    def get_current_stage(self):
        return self.stages[self.current_stage]["name"]

    def get_current_sublevel(self):
        return self.stages[self.current_stage]["sublevels"][self.current_sublevel]

    def next_sublevel(self):
        if self.current_sublevel < 2:
            self.current_sublevel += 1
            return True

        return self.next_stage()

    def next_stage(self):
        if self.current_stage < 5:
            self.current_stage += 1
            self.current_sublevel = 0
            return True

        return False

    def get_position(self):
        return (
            self.current_stage + 1,
            self.current_sublevel + 1
        )