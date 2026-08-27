from abc import ABC, abstractmethod


class HostInfo(ABC):

    def __init__(self):
        self.hostname = ""
        self.memory = ""
        self.cpu = ""
        self.ip = ""
        self.disk_size = ""

    @abstractmethod
    def get_hardware_info(self):
        """
        Fetch hardware information using OS-level commands.
        """
        pass

    def display_hardware_info(self):
        """
        Display hardware information in JSON format.
        """
        print("{")
        print(f'    "hostname": "{self.hostname}",')
        print(f'    "memory": "{self.memory}",')
        print(f'    "cpu": "{self.cpu}",')
        print(f'    "ip": "{self.ip}",')
        print(f'    "disk_size": "{self.disk_size}"')
        print("}")