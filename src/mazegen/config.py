import sys
from typing import Any
from .exception import ConfigException, print_to_sterr


def path_to_file(file: str) -> str:
    """Returns the path towards the file as a string"""
    file_path = sys.prefix.rpartition('/')[0]
    if file_path:
        file_path = file_path + '/'
    return f"{file_path + file}"


class ConfigParser:
    def __init__(self, filename: str):
        self.file = path_to_file(filename)
        self._file_data: dict[str, Any] = {}
        self._key_lst: list[str] = [
            "WIDTH",
            "HEIGHT",
            "ENTRY",
            "EXIT",
            "OUTPUT_FILE",
            "PERFECT",
            "SEED"]

    def parse_data(self) -> None:
        missing_lst = []
        try:
            for key in self._key_lst:
                with open(self.file, 'r') as caught:
                    for line in caught:
                        if line.strip().startswith(key):
                            data = line.partition("=")[2].strip()
                            self._file_data[key] = data
                            break
                if not self._file_data.__contains__(key):
                    if key == "SEED":
                        self._file_data[key] = None
                    else:
                        missing_lst.append(key)
                if missing_lst:
                        raise ConfigException("Missing important "
                                              "data in config.")
        except Exception as err:
            print_to_sterr(err)

    def validate_data(self) -> None:
        if self._file_data:
            for key, info in self._file_data.items():
                if key == "ENTRY" or key == "EXIT":
                    try:
                        lst = info.split(',')
                        x = int(lst[0])
                        y = int(lst[1])
                        if (x >= 0 and y >= 0):
                            self._file_data[key] = (x, y)
                        else:
                            raise ValueError("Invalid Coordinates.")
                    except Exception as err:
                        print_to_sterr(err)
                if key == "WIDTH" or key == "HEIGHT" or key == "SEED":
                    try:
                        data = int(info)
                        self._file_data[key] = data
                    except Exception as err:
                        print_to_sterr(err)
                if key == "PERFECT":
                    if info == "True":
                        self._file_data[key] = True
                    else:
                        self._file_data[key] = False
