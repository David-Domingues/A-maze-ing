from mazegen.cell import Cell
from random import choice


class Maze:
    """The maze, built by a grid of cells"""

    def __init__(self, nx, ny, ix=0, iy=0):
        """ Creates the maze grid.
        The maze consists of nx x ny cells and will be constructed starting
        at the cell indexed at (ix, iy).

        """

        self.nx, self.ny = nx, ny
        self.ix, self.iy = ix, iy
        self.maze_map = [[Cell(x, y) for y in range(ny)]
                         for x in range(nx)]

    def retrieve_cell(self, x: int, y: int):
        """Retrieves the Cell object at (x, y)"""

        return self.maze_map[x][y]

    def __str__(self):
        """Return the representation of the maze as a string"""

        maze_rows = ['-' * self.nx * 2]
        for y in range(self.ny):
            maze_row = ['|']
            for x in range(self.nx):
                if self.maze_map[x][y].walls["East"]:
                    maze_row.append(' |')
                else:
                    maze_row.append('  ')
            maze_rows.append(''.join(maze_row))
            maze_row = ['|']
            for x in range(self.nx):
                if self.maze_map[x][y].walls["South"]:
                    maze_row.append('-+')
                else:
                    maze_row.append(' +')
            maze_rows.append(''.join(maze_rows))
        return '\n'.join(maze_rows)

    def check_neighbours(self, cell):
        """Return a list of unvisited neighbours of the curr cell"""

        coords = [("West", (-1, 0)),
                  ("East", (1, 0)),
                  ("South", (0, 1)),
                  ("North", (0, -1))]
        neighbours = []
        for direction, (dx, dy) in coords:
            x2, y2 = cell.x + dx, cell.y + dy
            if (0 <= x2 < self.nx) and (0 <= y2 < self.ny):
                neighbour = self.retrieve_cell(x2, y2)
                if neighbour.has_all_wall():
                    neighbours.append((direction, neighbour))
        return neighbours

    def generate_maze(self):
        # Total number of cells
        cell_num = self.nx * self.ny
        cell_stack = []
        current_cell = self.retrieve_cell(self.ix, self.iy)
        # Total number of visited cells during the generation of the maze.
        cell_num_visited = 1

        while cell_num_visited < cell_num:
            neighbours = self.check_neighbours(current_cell)

            if not neighbours:
                # In case we reach a dead end we backtrack
                current_cell = cell_stack.pop()
                continue
            direction, next_cell = choice(neighbours)
            current_cell.remove_wall(next_cell, direction)
            cell_stack.append(current_cell)
            current_cell = next_cell
            cell_num_visited += 1
