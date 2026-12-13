from pydantic import BaseModel, Field
from pydantic_core import PydanticCustomError as PCE


class MazeValues(BaseModel):
    width: int
    heigth: int
    entry: tuple[int, int]
    exit: tuple[int, int]
    perfect: bool
    seed: int | None = None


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

    def create_maze(width, heigth) -> None:
        


