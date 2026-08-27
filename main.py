from hardware_info.windows_host import WindowsHost


def main():
    host = WindowsHost()

    host.get_hardware_info()

    print("=" * 50)
    print("       REAL TIME HARDWARE INFORMATION")
    print("=" * 50)

    host.display_hardware_info()


if __name__ == "__main__":
    main()