from dataclasses import dataclass
from enum import Enum
from logging import Logger
from termcolor import colored
from os import PathLike

class ErrorType(Enum):
    UnkownError,
    SyntaxError

@dataclass
class Location:
    start: int
    end: int
    line_start: int
    line_end: int
    path: PathLike
    source: str

    def __init__(self, path, source, start, end, line_start, line_end=line_start):
        self.start = start
        self.end = end
        self.line_start = line_start
        self.line_end = line_end
        self.path = path
        self.source = source

    def _line_offset(self, line: int) -> (int, int):
        try:
            new_lines = source.find('\n')
            if line == 0:
                return (0, new_lines[0])

            line = line - 1

            if line >= len(new_lines):
                raise
            elif line == len(new_lines) - 1:
                return (new_lines[-1] + 1, len(self.source))

            return (new_lines[line] + 1, new_lines[line + 1])
        except:
            raise Exception(f'Line {line} doesn\'t exist in {self.path}?')

    def __str__(self) -> str:
        start_offset, _ = self._line_offset(self.line_start)
        _, end_offset = self._line_offset(self.end)

        start = self.start - start_offset
        end = self.end - start_offset

        lines = self.source[start_offset:end_offset].splitlines()
        lines = f'{lines[:start]}{colored(lines[start:end], 'red')}{lines[end:]}'
        clean_lines = "\n\t".join(lines.splitlines())

        return f'{path}:{line_start}:{start}:\n\t{clean_lines}'

@dataclass
class Error:
    locations: List[Location]
    type: ErrorType

    def __init__(self, locations: List[Location], type=ErrorType.UnkownError):
        self.locations = locations
        self.type = type

    def __str__(self) -> str:
        ret = f'{self.type.name}'
        for location in locations:
            ret += f'in {str(location)}\n\n'

        return ret
