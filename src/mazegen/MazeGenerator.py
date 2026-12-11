import sys
from .exception import (MazeException,
                        ConfigException,
                        ArgsException,
                        print_to_sterr)
from . import config
from .structure import Cell, Maze


class MazeGenerator:
    """
    The Maze Generator Class
    
    Args:
        config str: the name of the config\0
        file to be processed for generation\0
    """
    def __init__(self, config: config.ConfigParser) -> None:
        k_lst = ["WIDTH", "HEIGHT"]
        for key in k_lst:
            try:
                if (config._file_data["WIDTH"] > 0 and
                    config._file_data["HEIGHT"] > 0):
                        self._width = config._file_data["WIDTH"]
                        self._height = config._file_data["HEIGHT"]
                else:
                    raise MazeException(f"Invalid value for {key}.")
            except Exception as err:
                 print_to_sterr(err)
        k_lst = ["ENTRY", "EXIT"]
        self._entry = config._file_data["ENTRY"]
        self._exit = config._file_data["EXIT"]
        try:
            if (self._entry[0] != self._exit[0] and
                self._entry[1] != self._exit[1]):
                pass
            else:
                 raise MazeException("Entry and Exit cannot "
                                     "overlap and must exist.")
        except Exception as err:
             print_to_sterr(err)
        self._output = config._file_data["OUTPUT_FILE"]
        self._seed = config._file_data["SEED"]
        self._maze = Maze(self._width, self._height)
