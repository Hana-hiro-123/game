class ControlSystem:
    def __init__(self):
    
        self.buttons = ["UP", "RIGHT", "DOWN", "LEFT"]

        self.actions = ["JUMP", "RIGHT", "DOWN", "LEFT"]

        self.previous_population = None

    def rotate_clockwise(self):
    
        self.actions = [
            self.actions[3],
            self.actions[0],
            self.actions[1],
            self.actions[2]
        ]

    def rotate_counter_clockwise(self):
     
        self.actions = [
            self.actions[1],
            self.actions[2],
            self.actions[3],
            self.actions[0]
        ]

    def update_population(self, new_population):
      

        if self.previous_population is None:
            self.previous_population = new_population
            return

        if new_population > self.previous_population:
            self.rotate_clockwise()

        elif new_population < self.previous_population:
            self.rotate_counter_clockwise()

        self.previous_population = new_population

    def get_action(self, button):
       
        if button not in self.buttons:
            return None

        index = self.buttons.index(button)
        return self.actions[index]

    def show_controls(self):
       

        for button, action in zip(self.buttons, self.actions):
            print(f"{button} -> {action}")