#!/usr/bin/env python3

# written by sqall
# twitter: https://twitter.com/sqall01
# blog: https://h4des.org
# github: https://github.com/sqall01
#
# Licensed under the MIT License.

"""
Short summary:
Search combinations of taint flags of loaded kernel modules that are an indicator of a malicious module.
A suspicious combination is an unsigned module flag with an out-of-tree build flag.

Requirements:
None

Reference:
https://twitter.com/CraigHRowland/status/1642263411437506561
"""

import os
import sys
from typing import List

from lib.state import load_state, store_state
from lib.util import output_finding, output_error
from lib.util_module import SystemModule, SystemModuleTaintFlag, get_system_modules

# Read configuration.
try:
    from config.config import ALERTR_FIFO, FROM_ADDR, TO_ADDR, STATE_DIR
    from config.search_tainted_modules import ACTIVATED, MODULES_WHITELIST
    MONITORING_MODE = False
    STATE_DIR = os.path.join(os.path.dirname(__file__), STATE_DIR, os.path.basename(__file__))
except:
    ALERTR_FIFO = None
    FROM_ADDR = None
    TO_ADDR = None
    ACTIVATED = True
    MODULES_WHITELIST = []
    MONITORING_MODE = False
    STATE_DIR = os.path.join("/tmp", os.path.basename(__file__))


def _get_suspicious_modules() -> List[SystemModule]:
    pass


def search_tainted_modules():

    # Decide where to output results.
    pass


if __name__ == '__main__':
    is_init_run = False
    if len(sys.argv) > 1:
        if "--init" in sys.argv:
            is_init_run = True
        if "--monitoring" in sys.argv:
            MONITORING_MODE = True

    # Script does not need to establish a state.
    if not is_init_run:
        search_tainted_modules()
