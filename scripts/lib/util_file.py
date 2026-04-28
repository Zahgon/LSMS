import os

from typing import List


class FileLocation:
    """
    Class that stores a location of a file or directory.
    """

    def __init__(self, location: str):
        self._location = location

    @property
    def location(self) -> str:
        pass


def apply_directory_whitelist(dir_whitelist: List[FileLocation], files: List[FileLocation]) -> List[FileLocation]:
    """
    Applies a whitelist containing directories to the given file list. The whitelist contains directories
    that are considered whitelisted. If the whitelist contains the directory "/home" then all files
    stored in "/home" are removed from the result (e.g., "/home/user/test.txt").

    :param dir_whitelist:
    :param files:
    :return: list of files that do not match whitelist
    """
    pass


def apply_file_whitelist(file_whitelist: List[FileLocation], files: List[FileLocation]) -> List[FileLocation]:
    """
    Applies a whitelist containing files to the given file list. The whitelist contains files
    that are considered whitelisted. If the whitelist contains the file "/home/user/test.txt" than all occurrences of
    this file in the file list will be removed.

    :param file_whitelist:
    :param files:
    :return: list of files that do not match whitelist
    """
    pass
