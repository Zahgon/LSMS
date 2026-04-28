import os
import json
import stat
from typing import Dict, Any

from .state import StateException
from .util_file import FileLocation


class StepLocation(FileLocation):
    def __init__(self, location: str, search_recursive: bool):
        super().__init__(location)
        self._search_recursive = search_recursive

    @property
    def search_recursive(self) -> bool:
        pass


class StepStateException(StateException):
    def __init__(self, msg: str):
        super().__init__(msg)


def load_step_state(state_dir: str) -> Dict[str, Any]:
    pass


def store_step_state(state_dir: str, state_data: Dict[str, Any]):
    # Create state dir if it does not exist.
    pass
