import re
from enum import Enum
from typing import Set, List, Dict, Any, cast


class SystemModuleException(Exception):
    pass


class SystemModuleState(Enum):
    INVALID = 0
    LIVE = 1
    LOADING = 2
    UNLOADING = 3

    @staticmethod
    def from_str(value: str):
        pass


class SystemModuleTaintFlag(Enum):
    """
    - https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/panic.c#n494
    - https://www.kernel.org/doc/Documentation/sysctl/kernel.txt (section "tainted")

         1 (P): proprietary module was loaded
         2 (F): module was force loaded
         4 (S): SMP kernel oops on an officially SMP incapable processor
         8 (R): module was force unloaded
        16 (M): processor reported a Machine Check Exception (MCE)
        32 (B): bad page referenced or some unexpected page flags
        64 (U): taint requested by userspace application
       128 (D): kernel died recently, i.e. there was an OOPS or BUG
       256 (A): an ACPI table was overridden by user
       512 (W): kernel issued warning
      1024 (C): staging driver was loaded
      2048 (I): workaround for bug in platform firmware applied
      4096 (O): externally-built ("out-of-tree") module was loaded
      8192 (E): unsigned module was loaded
     16384 (L): soft lockup occurred
     32768 (K): kernel has been live patched
     65536 (X): Auxiliary taint, defined and used by for distros
    131072 (T): The kernel was built with the struct randomization plugin
    """
    INVALID = 0
    PROPRIETARY_MODULE = 1
    FORCED_MODULE = 2
    CPU_OUT_OF_SPEC = 4
    FORCED_RMMOD = 8
    MACHINE_CHECK = 16
    BAD_PAGE = 32
    USER = 64
    DIE = 128
    OVERRIDDEN_ACPI_TABLE = 256
    WARN = 512
    CRAP = 1024
    FIRMWARE_WORKAROUND = 2048
    OOT_MODULE = 4096
    UNSIGNED_MODULE = 8192
    SOFTLOCKUP = 16384
    LIVEPATCH = 32768
    AUX = 65536
    RANDSTRUCT = 131072

    @staticmethod
    def from_str(value: str):
        pass


class SystemModule:

    def __init__(self,
                 name: str,
                 size: int,
                 reference_count: int,
                 state: SystemModuleState,
                 dependencies: Set[str],
                 taint_flags: Set[SystemModuleTaintFlag]):
        """
        Represents a module from /proc/modules

        @param name: module name
        @param size: size in bytes of the module
        @param reference_count: count of references to this module (documentation says "number of instances",
        but source code says reference count https://elixir.bootlin.com/linux/v6.12.6/source/kernel/module/procfs.c#L107)
        @param state: state of the module
        @param dependencies: name of modules that this module depends on
        @param taint_flags: taint flags for the module
        """
        self._name = name
        self._size = size
        self._reference_count = reference_count
        self._state = state
        self._dependencies = dependencies
        self._taint_flags = taint_flags

    def __eq__(self, other):
        pass

    def __hash__(self):
        pass

    def __str__(self):
        pass

    def to_dict(self) -> Dict[str, Any]:
        pass

    @staticmethod
    def from_dict(module_dict: Dict[str, Any]):
        pass

    @staticmethod
    def from_proc_modules_line(proc_line: str):
        """
        Parses a line from /proc/modules and creates a module object

        @param proc_line: line from /proc/modules to parse
        @return: module object parsed from argument line
        """
        pass

    @property
    def name(self) -> str:
        pass

    @property
    def size(self) -> int:
        pass

    @property
    def reference_count(self) -> int:
        pass

    @property
    def state(self) -> SystemModuleState:
        pass

    @property
    def dependencies(self) -> Set[str]:
        pass

    @property
    def taint_flags(self) -> Set[SystemModuleTaintFlag]:
        pass


def get_system_modules(modules_file: str = "/proc/modules") -> List[SystemModule]:
    """
    Gets the modules loaded into the kernel from /proc/modules
    :return:
    """
    pass
