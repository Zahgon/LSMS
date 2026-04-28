#!/usr/bin/env python3

# written by sqall
# twitter: https://twitter.com/sqall01
# blog: https://h4des.org
# github: https://github.com/sqall01
#
# Licensed under the MIT License.

"""
Short summary:
Searches for indicators that utmp, wtmp and btmp were tampered with.
These files keep track of all logins and logouts to the system.

utmp - maintains a full accounting of the current status of the system, system boot time (used by uptime),
recording user logins at which terminals, logouts, system events etc.

wtmp - acts as a historical utmp

btmp - records failed login attempts

The following detections are possible:

TypeError - the type of the utmp entry is invalid since only 1-9 are allowed as value according to utmp(5)

TimeZero - the timestamp is set to zero and hence the entry could be trashed by a malicious clean-up tool

TimeTooOld - the timestamp in the entry is older than the one configured and could be set by a malicious clean-up tool

TimeInconsistency - the timestamp in the entry is not in chronological order as it usually is the case
(except for a few seconds/minutes depending on the system load/state)

NOTE: On RaspberryPis there are entries in wtmp and utmp which trigger TimeZero detection. It seems that these
entries are generated during boot time when the system time is not yet initialized.

Requirements:
pip package `python-dateutil`

Reference:
- https://en.wikipedia.org/wiki/Utmp
- https://sandflysecurity.com/blog/using-linux-utmpdump-for-forensics-and-detecting-log-file-tampering
"""

import datetime
import enum
import os
import sys
from typing import Dict, List, Optional, cast

from lib.state import load_state, store_state
from lib.util import output_error, output_finding
from lib.util_utmp import UtmpEntry, parse_utmp_file

# Read configuration.
try:
    from config.config import ALERTR_FIFO, FROM_ADDR, TO_ADDR, STATE_DIR
    from config.search_utmp_tampering import ACTIVATED, UTMP_FILE_LOCATIONS, UTMP_OLDEST_ENTRY
    MONITORING_MODE = False
    STATE_DIR = os.path.join(os.path.dirname(__file__), STATE_DIR, os.path.basename(__file__))
except:
    ALERTR_FIFO = None
    FROM_ADDR = None
    TO_ADDR = None
    ACTIVATED = True
    MONITORING_MODE = False
    STATE_DIR = os.path.join("/tmp", os.path.basename(__file__))
    UTMP_FILE_LOCATIONS = ["/var/run/utmp", "/var/log/wtmp", "/var/log/btmp"]
    UTMP_OLDEST_ENTRY = datetime.datetime.now() - datetime.timedelta(days=3650)


class UtmpDetection(enum.Enum):
    Clean = 0
    TypeError = 1
    TimeZero = 2
    TimeTooOld = 3
    TimeInconsistency = 4


def _check_utmp_data(utmp_data: List[UtmpEntry], utmp_file: str) -> Dict[UtmpEntry, List[UtmpDetection]]:
    """
    Checks utmp data for suspicious entries.
    """
    pass


def _check_utmp_type(entry: UtmpEntry) -> UtmpDetection:
    """
    Checks the type value of the utmp entry for sanity.
    """
    pass


def _check_utmp_timestamp(prev: Optional[UtmpEntry], curr: UtmpEntry, utmp_file: str) -> UtmpDetection:
    """
    Checks the timestamp value of the utmp entry for sanity.
    """
    pass


def search_utmp_tampering():
    """
    Starts the search for utmp tampering indicators in all configured files.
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
        search_utmp_tampering()
