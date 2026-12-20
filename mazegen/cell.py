
class Cell:
    """A singular cell in the maze

    A maze "Cell" is a singluar component of the maze_grid system 
    which may or may not be surrounded by walls to the 
    North, East, South or West.

    """
    # A wall speparates a pair of cells in the N-S or W-E cardinal directions
    wall_pairs = {"North": "South",
                  "South": "North",
                  "East": "West",
                  "West": "East"}
    wall_values = {
        "North": 1,
        "East": 2,
        "South": 4,
        "West": 8
    }

    def __init__(self, x: int = 0, y: int = 0) -> None:
        """Create the cell at (x,y) separated by walls"""

        self.x, self.y = x, y
        self.walls = 15
        self.visited = False
        self.forty_two_cells = False

    def has_all_walls(self):
        """Checks if the cell is surrounded by all of its walls"""

        return self.walls

    def remove_wall(self, other, wall: str):
        """Removes the wall between its own and the neighbor"""

        self.walls -= self.wall_values[wall]
        other.walls -= other.wall_values[other.wall_pairs[wall]]

    # def check_neighbors(self, cols, rows, grid_cells):
    #     neighbors = []
    #     North = self.check_cells(self.x, self.y - 1, cols, rows, grid_cells)
    #     West = self.check_cells(self.x, self.y - 1, cols, rows, grid_cells)
    #     South = self.check_cells(self.x, self.y - 1, cols, rows, grid_cells)
    #     East = self.check_cells(self.x, self.y - 1, cols, rows, grid_cells)
    #     if North and not North.visited:
    #         neighbors.append(North)
    #     if West and not West.visited:
    #         neighbors.append(West)
    #     if South and not South.visited:
    #         neighbors.append(South)
    #     if East and not East.visited:
    #         neighbors.append(East)
    #     if neighbors:
    #         return choice(neighbors)
    #     else:
    #         return False


# def main():
#     cell = Cell()
#     other_cell = Cell(1, 0)
#     print(cell.walls)
#     cell.remove_wall(other_cell, "East")
#     print(cell.walls)
#     print(other_cell.walls)


# if __name__ == "__main__":
#     main()
