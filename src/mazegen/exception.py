
"""Custom Exceptions for the Maze Generator"""

import sys


def print_to_sterr(msg: str = "") -> None:
    """
    Prints error message to standard error.

    Args:
        msg (str): The error message to print.
    """
    sys.stderr.write(f"[ERROR]: {msg}\n")


class MazeException(Exception):
    """Base Exception Class for Maze Generation Errors"""
    def __init__(self, args: str="") -> None:
        super().__init__(args)


class ArgsException(MazeException):
    """Maze Exception for argument exceptions"""
    def __init__(self, args: str = "") -> None:
        super().__init__(args)


class ConfigException(MazeException):
    """Maze Exception for config exceptions"""
    def __init__(self, args: str = "") -> None:
        super().__init__(args)
