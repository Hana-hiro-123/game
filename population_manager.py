class PopulationManager:
    def __init__(self):
        self.current_population = None

    def update_population(self, population):
        if not isinstance(population, int):
            raise ValueError("Population must be an integer.")

        if population < 0:
            raise ValueError("Population cannot be negative.")

        self.current_population = population

    def get_population(self):
        return self.current_population

    def get_last_digit(self):
        if self.current_population is None:
            return None

        return self.current_population % 10
    