class Player:
    def __init__(self, control_system):
        self.control_system = control_system

        self.x = 0
        self.y = 0

    def press(self, button):
        action = self.control_system.get_action(button)

        if action == "JUMP":
            self.jump()

        elif action == "RIGHT":
            self.move_right()

        elif action == "LEFT":
            self.move_left()

        elif action == "DOWN":
            self.move_down()

    def jump(self):
        print("Player jumps!")

    def move_right(self):
        self.x += 1
        print("Player moves right!")

    def move_left(self):
        self.x -= 1
        print("Player moves left!")

    def move_down(self):
        self.y -= 1
        print("Player moves down!")