import subprocess
import socket

from .host_info import HostInfo


class WindowsHost(HostInfo):

    def __init__(self):
        super().__init__()

    def run_command(self, command):
        """
        Execute a Windows command and return its output.
        """
        try:
            result = subprocess.run(
                command,
                capture_output=True,
                text=True,
                shell=True
            )

            if result.returncode == 0:
                return result.stdout.strip()

            return "Not Available"

        except Exception:
            return "Not Available"

    def get_hardware_info(self):
        """
        Fetch hardware information from the Windows system.
        """

        # Hostname
        self.hostname = socket.gethostname()

        # CPU information
        cpu_output = self.run_command(
            "powershell -Command "
            "\"(Get-CimInstance Win32_Processor).Name\""
        )

        self.cpu = cpu_output if cpu_output else "Not Available"

        # Memory information
        memory_output = self.run_command(
            "powershell -Command "
            "\"(Get-CimInstance Win32_ComputerSystem).TotalPhysicalMemory\""
        )

        try:
            memory_bytes = int(memory_output)
            memory_gb = memory_bytes / (1024 ** 3)
            self.memory = f"{memory_gb:.2f} GB"
        except (ValueError, TypeError):
            self.memory = "Not Available"

        # IP address
        try:
            self.ip = socket.gethostbyname(self.hostname)
        except socket.error:
            self.ip = "Not Available"

        # Disk size
        disk_output = self.run_command(
            "powershell -Command "
            "\"(Get-CimInstance Win32_DiskDrive | "
            "Measure-Object -Property Size -Sum).Sum\""
        )

        try:
            disk_bytes = int(disk_output)
            disk_gb = disk_bytes / (1024 ** 3)
            self.disk_size = f"{disk_gb:.2f} GB"
        except (ValueError, TypeError):
            self.disk_size = "Not Available"