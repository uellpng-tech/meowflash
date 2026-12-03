import threading
import sys
from src.meowflash.interface import ini_interface
from src.meowflash.hardware import monitor_usb, monitor_usb_WMI

def main():

    if sys.platform.startswith("linux"):
        threading.Thread(target=ini_interface).start()
        threading.Thread(target=monitor_usb).start()

    elif sys.platform.startswith("win32"):
        threading.Thread(target=ini_interface).start()
        threading.Thread(target=monitor_usb_WMI).start()


if __name__ == "__main__":
    main()