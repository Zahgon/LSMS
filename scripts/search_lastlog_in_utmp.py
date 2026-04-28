#!/usr/bin/env python3

# written by sqall
# twitter: https://twitter.com/sqall01
# blog: https://h4des.org
# github: https://github.com/sqall01
#
# Licensed under the MIT License.

"""
Short summary:
Searches if all lastlog entries are also present in utmp and wtmp files. Otherwise, indicators for tampered
utmp and wtmp files are found.

lastlog - contains an entry of the last login of a user

utmp - maintains a full accounting of the current status of the system, system boot time (used by uptime),
recording user logins at which terminals, logouts, system events etc.

wtmp - acts as a historical utmp

Requirements:
pip package `python-dateutil`

Reference:
- https://en.wikipedia.org/wiki/Utmp
- https://sandflysecurity.com/blog/using-linux-utmpdump-for-forensics-and-detecting-log-file-tampering
"""

import os
import sys
from typing import List

from lib.state import load_state, store_state
from lib.util import output_error, output_finding
from lib.util_utmp import UtmpEntry, parse_utmp_file
from lib.util_lastlog import LastlogEntry, parse_lastlog_file

# Read configuration.
try:
    from config.config import ALERTR_FIFO, FROM_ADDR, TO_ADDR, STATE_DIR
    from config.search_lastlog_in_utmp import ACTIVATED, UTMP_FILE_LOCATIONS, LASTLOG_FILE_LOCATION, \
        PASSWD_FILE_LOCATION
    MONITORING_MODE = False
    STATE_DIR = os.path.join(os.path.dirname(__file__), STATE_DIR, os.path.basename(__file__))
except:
    ALERTR_FIFO = None
    FROM_ADDR = None
    TO_ADDR = None
    ACTIVATED = True
    MONITORING_MODE = False
    STATE_DIR = os.path.join("/tmp", os.path.basename(__file__))
    UTMP_FILE_LOCATIONS = ["/var/run/utmp", "/var/log/wtmp"]
    LASTLOG_FILE_LOCATION = "/var/log/lastlog"
    PASSWD_FILE_LOCATION = "/etc/passwd"


def _check_lastlog_in_umtp(lastlog_data: List[LastlogEntry], utmp_data: List[UtmpEntry]) -> List[LastlogEntry]:
    """
    Checks if lastlog data is part of the utmp data.
    :param lastlog_data: List of LastlogEntry objects to check
    :param utmp_data: List of UtmpEntry objects to check against
    :return: List of LastlogEntry objects that are missing in the utmp data
    """
    pass


def search_lastlog_in_utmp():
    """
    Starts the search if lastlog entries are present in utmp files.
    """
    pass


if __name__ == '__main__':
    is_init_run = False
    if len(sys.argv) == 2:
        if sys.argv[1] == "--init":
            is_init_run = True
        if "--monitoring" in sys.argv:
            MONITORING_MODE = True

    # Script does not need to establish a state.
    if not is_init_run:
        search_lastlog_in_utmp()
