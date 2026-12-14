import time
import winsound

import psutil

TARGET = 89  # alert at this battery percentage

while True:
    battery = psutil.sensors_battery()

    if battery and battery.power_plugged and battery.percent >= TARGET:
        winsound.Beep(1200, 800)
        time.sleep(5)
    else:
        time.sleep(10)
