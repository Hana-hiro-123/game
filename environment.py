class Environment:
    def __init__(self):
        self.environments = {
            "Mountain": {
                "gravity": "normal",
                "obstacles": ["rock", "cliff"],
                "hazards": ["falling_rock"]
            },

            "Ocean": {
                "gravity": "normal",
                "obstacles": ["coral", "shipwreck"],
                "hazards": ["strong_current"]
            },

            "Volcano": {
                "gravity": "normal",
                "obstacles": ["rock", "lava_rock"],
                "hazards": ["lava", "eruption"]
            },

            "Earth": {
                "gravity": "normal",
                "obstacles": ["building", "vehicle"],
                "hazards": ["earthquake"]
            },

            "Sky": {
                "gravity": "low",
                "obstacles": ["cloud", "floating_platform"],
                "hazards": ["strong_wind"]
            },

            "Space": {
                "gravity": "very_low",
                "obstacles": ["asteroid", "debris"],
                "hazards": ["space_debris"]
            }
        }

    def get_environment(self, name):
        return self.environments.get(name)

    def get_gravity(self, name):
        environment = self.get_environment(name)

        if environment is None:
            return None

        return environment["gravity"]

    def get_obstacles(self, name):
        environment = self.get_environment(name)

        if environment is None:
            return []

        return environment["obstacles"]

    def get_hazards(self, name):
        environment = self.get_environment(name)

        if environment is None:
            return []

        return environment["hazards"]