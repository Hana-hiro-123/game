class ControlSystem:
    def __init__(self):
        # Physical keyboard buttons
        self.buttons = ["UP", "RIGHT", "DOWN", "LEFT"]

        # What each button currently means
        self.actions = ["JUMP", "RIGHT", "DOWN", "LEFT"]

        # Last digit of the previous population value
        self.previous_digit = None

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

    def update_population(self, population):
        # Extract only the last digit
        new_digit = population % 10

        # First population value: establish the starting point
        if self.previous_digit is None:
            self.previous_digit = new_digit
            return

        # Move one step forward in the 0-9 cycle
        if new_digit == (self.previous_digit + 1) % 10:
            self.rotate_clockwise()

        # Move one step backward in the 0-9 cycle
        elif new_digit == (self.previous_digit - 1) % 10:
            self.rotate_counter_clockwise()

        # Remember the current digit
        self.previous_digit = new_digit

    def get_action(self, button):
        if button not in self.buttons:
            return None

        index = self.buttons.index(button)
        return self.actions[index]

    def show_controls(self):
        for button, action in zip(self.buttons, self.actions):
            print(f"{button} -> {action}")