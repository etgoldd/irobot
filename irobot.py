DIRECTIONS = {
    "up": (0, -1),
    "down": (0, 1),
    "right": (1, 0),
    "left": (-1, 0)
}


def fix_num(coord: int) -> int:
    """
    Forces the coord to be within the 0<x<5 defined range, was useful enough to define this function
    """
    return max(min(coord, 4), 0)


def wash_line(board: list[list[str]],
              start: list[int],
              delta: tuple[int, int]) -> None:
    """
    Takes in the board, a starting point, and the delta, and draws x's on the board such that
    straight lines are drawn between the starting point and the starting point + delta per coordinate

    :param board: The grid to wash the line on
    :param start: The starting point, a pair of integers
    :param delta: The length the function should draw
    """
    d_x, d_y = delta
    start_x, start_y = start
    end_x, end_y = start_x + d_x, start_y + d_y
    start_x = fix_num(min(start_x, end_x))
    start_y = fix_num(min(start_y, end_y))
    for offset in range(0, abs(d_x)):
        board[start_y][start_x + offset] = "x"
    for offset in range(0, abs(d_y)):
        board[start_y + offset][start_x] = "x"


def move_bot(board: list[list[str]],
             bot_loc: list[int],
             delta: tuple[int, int],
             washing: bool,
             ) -> None:
    if washing:
        wash_line(board, bot_loc, delta)
    d_x, d_y = delta
    x, y = bot_loc
    x, y = fix_num(x + d_x), fix_num(y + d_y)
    bot_loc[0], bot_loc[1] = x, y


def print_board(board: list[list[str]]) -> None:
    for row in board:
        for item in row:
            print(item, end=" ")
        print()


def main() -> None:
    board = [["." for _ in range(5)] for _ in range(5)]
    instructions = input("Instructions: ").split(" ")
    direction = "right"
    washing = False
    bot_loc = [0, 0]
    for instruction in instructions:
        if instruction in DIRECTIONS:
            direction = instruction
            continue
        elif instruction == "on":
            washing = True
            x, y = bot_loc
            board[y][x] = "x"
            continue
        elif instruction == "off":
            washing = False
            continue
        try:
            movement = int(instruction)
        except Exception:
            continue
        movement = max(int(movement), 0)
        x, y = DIRECTIONS[direction]
        delta = (x * movement, y * movement)
        move_bot(board, bot_loc, delta, washing)
        print(bot_loc)
    print_board(board)


if __name__ == '__main__':
    main()
