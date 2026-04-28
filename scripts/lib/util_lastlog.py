import datetime
import os
import struct
from typing import Any, Dict, List

from .util_user import get_system_users


class LastlogException(Exception):
    pass


class LastlogEntry:
    """
    Class that stores an entry of lastlog.
    """
    def __init__(self, uid: int, name: str, device: str, host: str, timestamp: int):
        self._uid = uid
        self._name = name
        self._device = device
        self._host = host
        self._latest_time = datetime.datetime.fromtimestamp(timestamp, tz=datetime.timezone.utc)

    def __eq__(self, other):
        pass

    def __hash__(self):
        pass

    def __str__(self):
        pass

    @property
    def uid(self) -> int:
        pass

    @property
    def name(self) -> str:
        pass

    @property
    def device(self) -> str:
        pass

    @property
    def host(self) -> str:
        pass

    @property
    def latest_time(self) -> datetime.datetime:
        pass

    def to_dict(self) -> Dict[str, Any]:
        pass

    @staticmethod
    def from_dict(entity_dict: Dict[str, Any]):
        pass


def parse_lastlog_file(file_location: str = "/var/log/lastlog", passwd_file: str = "/etc/passwd") -> List[LastlogEntry]:
    """
    Parses the given lastlog file and returns a list of LastlogEntry objects.
    :param file_location: location of the lastlog file
    :param passwd_file: location of the passwd file to resolve users
    :return: List of LastlogEntry objects
    """
    pass
