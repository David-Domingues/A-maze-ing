from mazegen.maze_py import Maze

if __name__ == "__main__":
    # Maze dimensions (ncols, nrows)
    nx, ny = 4, 4

    # Maze entry position
    ix, iy = 0, 0

    maze = Maze(nx, ny, ix, iy)
    maze.generate_maze()

    print(maze)
