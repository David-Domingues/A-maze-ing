from sys import argv
from src.mazegen.config import ConfigParser
import src.mazegen.MazeGenerator as Maze


if __name__ == "__main__":
    if len(argv) == 2:
        temp = ConfigParser(argv[1])
        temp.parse_data()
        temp.validate_data()
        maze = Maze.MazeGenerator(temp)
        for cell in maze._maze._matrix:
            print(f"({cell._x},{cell._y})")
        
    else:
        print("Nope.avi")
