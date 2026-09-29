from population_manager import PopulationManager


population = PopulationManager()


print("=== Initial state ===")
print("Population:", population.get_population())
print("Last digit:", population.get_last_digit())


print("\n=== Update population ===")
population.update_population(8123456781)

print("Population:", population.get_population())
print("Last digit:", population.get_last_digit())


print("\n=== Update population again ===")
population.update_population(8123456782)

print("Population:", population.get_population())
print("Last digit:", population.get_last_digit())