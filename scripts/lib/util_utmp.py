import datetime
import re
import subprocess
from dateutil import parser
from typing import Any, Dict, List


class UtmpException(Exception):
    pass


class UtmpEntry:
    """
    Class that stores an entry of an utmp file.
    """
    def __init__(self,
                 line: str):
        pass

    def __eq__(self, other):
        pass

    def __hash__(self):
        pass

    def __str__(self):
        pass

    @property
    def line(self) -> str:
        pass

    @property
    def ut_type(self) -> int:
        pass

    @property
    def ut_pid(self) -> int:
        pass

    @property
    def ut_id(self) -> str:
        pass

    @property
    def ut_user(self) -> str:
        pass

    @property
    def ut_line(self) -> str:
        pass

    @property
    def ut_host(self) -> str:
        pass

    @property
    def ut_addr_v6(self) -> str:
        pass

    @property
    def ut_time(self) -> datetime.datetime:
        pass

    def to_dict(self) -> Dict[str, Any]:
        pass

    @staticmethod
    def from_dict(utmp_dict: Dict[str, Any]):
        pass


def parse_utmp_dump_line(line: str) -> UtmpEntry:
    """
    Parse an utmp dump line into a UtmpEntry object.
    """
    pass


def parse_utmp_file(file_location: str) -> List[UtmpEntry]:
    """
    Parse an utmp file into a list of UtmpEntry objects.
    """
    pass
