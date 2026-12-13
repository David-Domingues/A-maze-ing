from enum import Enum


class maze_characters(Enum):
    EMPTY = " "
    START = "@"
    END = "&"
    WALL = chr(9608)
