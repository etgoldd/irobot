DIMENSIONS = 3
SIZE = 5
INVALID_INPUT_MESSAGE = "Invalid input, try again!"


class Board:
    def __init__(self, size: int) -> None:
        self.size = size
        self.space = ["."] * (size ** DIMENSIONS)

    def fill_line(self, axis: int, filling: str, start: list, count: int) -> None:
        """
        Fills a line on the board along the specified axis with the given filling character.

        :param axis: The axis on which to fill, starts at 0
        :param filling: The character to fill the board with
        :param start: The starting index to begin filling from
        :param count: The number of squares to fill
        """
        step_size = self.size ** axis
        start_index = 0
        for dimension, value in enumerate(start):
            start_index += value * self.size ** dimension
        for square_index in range(start_index, start_index + step_size * count, step_size):
            self.space[square_index] = filling

    def print_plane(self, axis1: int, axis2: int, point: list[int]) -> None:
        """
        Prints a 2D plane of the board defined by axis1 and axis2, given a some point that will be on the board.
        :param axis1: The first axis of the plane to print
        :param axis2: The second axis of the plane to print
        :param point: A point on the board to define the other dimensions
        """
        offset = 0
        for i in range(DIMENSIONS):
            if i in (axis1, axis2):
                continue
            offset += point[i] * self.size ** i
        for y in range(self.size):
            for x in range(self.size):
                square_index = offset + x * self.size ** axis1 + y * self.size ** axis2
                print(self.space[square_index], end=" ")
            print(" ")


class IRobot:
    def __init__(self, board: Board) -> None:
        self.direction = 0  # Defined as the index of the one in the one-hot
        # vector that theoretically represents the direction
        self.negative = False
        self.position = [0] * DIMENSIONS
        self.board = board
        self.current_character = "."

    def turn(self, direction: int, negative: bool) -> None:
        """
        A turn in N dimensions is defined by a permutation of the direction vector.
        Since the bot can only face one way, its a just one-hot vector, so just new index of the 1
        :param direction: Index of the axis that the robot should face
        :param negative: True if the bot should go the negative direction of the axis
        """
        if not 0 <= direction < DIMENSIONS:
            raise ValueError("Bad Direction")
        self.direction = direction
        self.negative = negative

    def move(self, count: int) -> None:
        """
        Move in the current direction <count> squares
        :param count: The amount of steps to take
        """
        count_max = self.board.size - self.position[self.direction] * (-1 if self.negative else 1)
        count = min(count, count_max)
        self.board.fill_line(self.direction, self.current_character, self.position, count)
        self.position[self.direction] += count


def get_vector_from_user(prompt: str) -> list[int]:
    while True:
        vector_str = input(prompt)
        axis_values = vector_str.split(" ")
        if len(axis_values) != DIMENSIONS:
            print(INVALID_INPUT_MESSAGE)
            continue
        try:
            vector = [int(value) for value in axis_values]
        except ValueError:
            print(INVALID_INPUT_MESSAGE)
            continue
        if any(not (0 <= value < SIZE) for value in vector):
            print(INVALID_INPUT_MESSAGE)
            continue
        return vector


def manage_board_print(board: Board) -> None:
    while (axies_str := input(f"""
            Enter two axies to see the corresponding plane in the board. Enter 'X Y' where
             X and Y are the axies (0 - {DIMENSIONS - 1}), or \'x\' to exit the program: """)).lower() != "x":
        axies = axies_str.split(" ")
        if len(axies) != 2:
            print(INVALID_INPUT_MESSAGE)
            continue
        x_str, y_str = axies
        try:
            x, y = int(x_str), int(y_str)
        except ValueError:
            print(INVALID_INPUT_MESSAGE)
            continue
        if not (0 <= x < DIMENSIONS and 0 <= y < DIMENSIONS):
            print(INVALID_INPUT_MESSAGE)
            continue
        if x == y:
            print(INVALID_INPUT_MESSAGE)
            continue
        prompt = "Enter a point on the board to define the other dimensions (space-separated integers): "
        point = get_vector_from_user(prompt)
        board.print_plane(x, y, point)


def main() -> None:
    board = Board(SIZE)
    robot = IRobot(board)
    print("""
Instructions format:
- To turn: "turn:<axis>:<n/anything else>" where axis to face and n/anything else is whether to go negative or positive
- To move: "<steps>" where steps is the number of steps to move forward in the current direction
- To turn writing on: "on"
- To turn writing off: "off"
Invalid instructions will be ignored.
""")
    instructions = input("Instructions: ").split(" ")
    for instruction in instructions:
        arguments = instruction.split(":")
        instruction = arguments.pop(0)
        if instruction == "turn":
            if len(arguments) != 2:
                continue
            direction_str, negative_str = arguments
            negative = negative_str.lower() == "n"
            try:
                direction = int(direction_str)
                robot.turn(int(direction), negative)
            except (ValueError, TypeError):
                continue
        elif instruction == "on":
            robot.current_character = "X"
        elif instruction == "off":
            robot.current_character = "."
        try:
            steps = int(instruction)
            robot.move(steps)
        except ValueError:
            continue
    manage_board_print(board)


if __name__ == '__main__':
    main()
