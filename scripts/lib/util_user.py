from typing import List


class PasswdException(Exception):
    pass


class SystemUser:

    def __init__(self,
                 name: str,
                 password: str,
                 uid: int,
                 gid: int,
                 info: str,
                 home: str,
                 shell: str):
        self._name = name
        self._password = password
        self._uid = uid
        self._gid = gid
        self._info = info
        self._home = home
        self._shell = shell

    def __eq__(self, other):
        pass

    def __hash__(self):
        pass

    def __str__(self):
        pass

    @staticmethod
    def from_passwd_line(passwd_line: str):
        line_split = passwd_line.split(":")
        if len(line_split) != 7:
            raise ValueError("Illegal line: %s" % passwd_line)
        return SystemUser(line_split[0],
                          line_split[1],
                          int(line_split[2]),
                          int(line_split[3]),
                          line_split[4],
                          line_split[5],
                          line_split[6])

    @property
    def name(self) -> str:
        pass

    @property
    def password(self) -> str:
        pass

    @property
    def uid(self) -> int:
        pass

    @property
    def gid(self) -> int:
        pass

    @property
    def info(self) -> str:
        pass

    @property
    def home(self) -> str:
        pass

    @property
    def shell(self) -> str:
        pass

def get_system_users(passwd_file: str = "/etc/passwd") -> List[SystemUser]:
    """
    Gets the system's users from /etc/passwd
    :return:
    """
    user_list = []
    try:
        with open(passwd_file, 'rt') as fp:
            for line in fp:
                if line.strip() == "":
                    continue
                user_list.append(SystemUser.from_passwd_line(line.strip()))

    except Exception as e:
        raise PasswdException(str(e))

    return user_list
