from random import choice
from cell import Cell


directions = {
    ("North", (0, -1)),
    ("East", (1, 0)),
    ("South", (0, 1)),
    ("West", (-1, 0))
}


class MazeGen:
    def __init__(
        self, width: int, heigth: int, entry: tuple[int, int],
        exit: tuple[int, int], perfect: bool, seed: int | None = None
    ) -> None:
        self._width = width
        self._heigth = heigth
        self._entry = entry
        self._exit = exit
        self._perfect = perfect
        self._seed = seed
        self._grid: list[list[list[Cell]]] = []
        self._maze: list[Cell] = []
        self._borders: list[Cell] = []

    def create_grid(self) -> None:
        self._grid = [
            [
                Cell(x, y) for y in range(self._heigth)
                ]
            for x in range(self._width)
            ]

    def retrieve_cell(self, x: int, y: int) -> Cell:
        return self._grid[x][y]

    def find_neighbours(self, cell) -> list[Cell]:
        neighbours = []
        for coord, (dir_x, dir_y) in directions:
            cell_x, cell_y = cell.x + dir_x, cell.y + dir_y
            neighbour = self.retrieve_cell(cell_x, cell_y)
            if (0 <= cell_x < self._width) and (0 <= cell_y < self._heigth):
                if neighbour.has_all_walls() == 15:
                    neighbours.append((coord, neighbour))
        return neighbours

    def make_walled_maze(self):
        maze_area = self._width * self._heigth
        cell_stack = []
        current_cell = self.retrieve_cell(0, 0)
        cell_count = 0
        while cell_count < maze_area:
            if current_cell.x + 1 < self._width:
                next_cell = self.retrieve_cell(current_cell.x + 1,
                                               current_cell.y)
                cell_stack.append(current_cell)
                current_cell = next_cell
            elif current_cell.y + 1 < self._heigth:
                next_cell = self.retrieve_cell(0,
                                               current_cell.y + 1)
                cell_stack.append(current_cell)
                current_cell = next_cell
            elif current_cell.x == self._width - 1 and current_cell.y == self._heigth - 1:
                cell_stack.append(current_cell)
                return cell_stack

            cell_count += 1
        return cell_stack

    def set_borders(self) -> None:
        # TODO refactor this code in a better manner
        self._borders = []
        cell_stack = self.make_walled_maze()
        maze_edges = [(0, self._width - 1), (0, self._heigth - 1)]
        for cell in cell_stack:
            if cell.x in maze_edges[0] or cell.y in maze_edges[1]:
                if cell.x == 0 and cell.y == 0:
                    self._borders.append((cell, "Upleft"))
                elif cell.x == self._width - 1 and cell.y == 0:
                    self._borders.append((cell, "Uprigth"))
                elif cell.x == 0 and cell.y == self._heigth - 1:
                    self._borders.append((cell, "Downleft"))
                elif cell.x == self._width - 1 and cell.y == self._heigth - 1:
                    self._borders.append((cell, "Downrigth"))
                elif cell.x == 0:
                    self._borders.append((cell, "West"))
                elif cell.x == self._width - 1:
                    self._borders.append((cell, "East"))
                elif cell.y == 0:
                    self._borders.append((cell, "North"))
                elif cell.y == self._heigth - 1:
                    self._borders.append((cell, "South"))

    def generate_maze(self):
        # TODO: maze_area should be in the class
        # TODO: define the border functions so it does not break them
        maze_area = self._width * self._heigth
        cell_stack = []
        entry_x, entry_y = self._entry[0], self._entry[1]
        current_cell = self.retrieve_cell(entry_x, entry_y)
        for _ in range(maze_area):
            neighbours = self.find_neighbours(current_cell)
            if not neighbours:
                current_cell = cell_stack.pop()
                continue
        direction, next_cell = choice(neighbours)
        if current_cell not in self._borders[0] and self._borders[1]:
            current_cell.remove_wall(next_cell, direction)
        cell_stack.append(current_cell)
        current_cell = next_cell
# Debugging helping functions:


def create_maze() -> None:
    maze = MazeGen(
        4, 4, (0, 0), (4, 4),
        True, 1
    )
    maze.create_grid()
    print(maze.make_walled_maze())
    print(len(maze.make_walled_maze()))
    maze.generate_maze()
    print(maze)


def view_borders():
    maze = MazeGen(
        4, 4, (0, 0), (4, 4),
        True, 1
    )
    maze.create_grid()
    maze.set_borders()
    print(maze._borders)


if __name__ == "__main__":
    # create_maze()
    view_borders()
