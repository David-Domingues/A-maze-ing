from maze_generator import MazeGen

colors = [
    '\033[31m',
    '\033[32m',
    '\033[33m',
    '\033[34m',
    '\033[35m',
    '\033[36m',
    '\033[37m'
]


def display_generator(cell, color_wall, color_cell):
    cell_display = ""
    if (cell.walls & 1):
        cell_display += f"{colors[color_wall]}───"
    if (cell.walls & 2):
        cell_display += f"{colors[color_wall]}▏"
    cell_display += f"{colors[color_cell]}●"
    if (cell.walls & 4):
        cell_display += f"{colors[color_wall]}───"
    if (cell.walls & 8):
        cell_display += f"{colors[color_wall]}▕"
    return cell_display


def show_maze(maze, color_wall: int, color_cell: int) -> None:
    maze.create_grid()
    cell_list = maze.make_walled_maze()
    for _ in range(maze._width):
        for cell in cell_list:
            print(display_generator(cell,
                                    color_wall,
                                    color_cell),
                  end="")
    print("\033[0m")


if __name__ == "__main__":
    maze = MazeGen(
     4, 4, (0, 0), (4, 4),
     True, 1
    )
    show_maze(maze, 0, 1)
