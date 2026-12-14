# Battery Alert

Beeps when your laptop is plugged in and the battery reaches 89%,
so you remember to unplug the charger.

## Requirements
- Windows
- Python 3, added to PATH

## Setup
```
pip install -r requirements.txt
```

## Run
Double-click `battery_alert.bat`. It runs in the background.

## Run at startup
Press Win+R, type `shell:startup`, and put a **shortcut** to
`battery_alert.bat` in that folder.

## Settings
Change `TARGET` in `battery_alert.py`.

## Stop
Unplug the charger to stop the beeping. To quit the app, end
`pythonw.exe` in Task Manager.
