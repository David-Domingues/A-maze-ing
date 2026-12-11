class Cell:
    def __init__(self, x: int=0, y: int=0) -> None:
        if x >= 0 and y >= 0:
            self._x = x
            self._y = y
        self._visited = False
        self._north = True
        self._east = True
        self._west = True
        self._south = True


class Maze:
    def __init__(self, width: int, height: int) -> None:
        self._matrix: list[Cell] = []
        for i in range(0, width):
            for j in range(0, height):
                node = Cell(x=i,y=j)
                self._matrix.append(node)
