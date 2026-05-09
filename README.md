# Roomba 980 Control

Small Windows-friendly tools for controlling an iRobot Roomba 980 over its micro USB serial/Open Interface connection.

This repo was tested with:

- Roomba 980 connected by a data-capable micro USB cable
- Windows PowerShell
- Python 3.12
- `pyserial`
- USB serial port detected as `COM5`
- Open Interface baud rate: `57600`

## Safety

Start with the robot lifted slightly off the floor, or placed where a short movement cannot pull the USB cable. The drive command enters Safe mode, moves briefly, and then sends a stop packet, but the robot is still a physical machine.

Keep movement tests short until you trust your cable routing.

## Setup

Install Python dependencies:

```powershell
cd C:\Prj\roomba-980-control
python -m pip install -r requirements.txt
```

This repository only includes the USB serial workflow that was tested on the robot.

## Connect The Robot

Use a data-capable micro USB cable. A charging-only cable will not create a COM port.

If the robot does not appear as a USB serial device, put the Roomba into its built-in test/diagnostic mode and reconnect USB:

1. Remove the Roomba from the dock.
2. Hold `CLEAN` and `HOME`.
3. Press `SPOT` six times.
4. Release `CLEAN` and `HOME`.
5. Wait for the diagnostic tone.
6. Plug in the micro USB cable.

List detected serial ports:

```powershell
python .\roomba980.py ports
```

Expected working example:

```text
COM5    USB シリアル デバイス (COM5)    USB VID:PID=27A6:0002 ...
```

## Verify Open Interface

Ping the robot:

```powershell
python .\roomba980.py --port COM5 ping
```

On the tested robot, this returned:

```text
COM5 at 57600: got OI mode byte 1
```

On this robot, `57600` was the verified baud rate.

## Verified Commands

Read sensors:

```powershell
python .\roomba980.py --port COM5 sensors
```

Move forward very briefly:

```powershell
python .\roomba980.py --port COM5 drive --velocity 100 --radius 32767 --seconds 0.6
```

Move backward very briefly:

```powershell
python .\roomba980.py --port COM5 drive --velocity -100 --radius 32767 --seconds 0.6
```

Stop:

```powershell
python .\roomba980.py --port COM5 stop
```

## Sensor Output

Example:

```text
oi_mode            1
bumps_wheel_drops  0 bits (none)
wall               0 0/1
distance           35 mm since last read
angle              0 deg since last read
charging_state     0
voltage            15725 mV
current            -234 mA
temperature        18 C
charge             2879 mAh
capacity           3414 mAh
left_encoder       205 counts
right_encoder      118 counts
```

Useful fields:

- `oi_mode`: Open Interface mode. `1` means Passive.
- `bumps_wheel_drops`: bumper and wheel-drop bitfield. `0` means none triggered.
- `wall`: wall sensor, usually `0` or `1`.
- `distance`: millimeters traveled since the last read.
- `angle`: degrees turned since the last read.
- `voltage`: battery voltage in mV.
- `current`: battery current in mA. Negative usually means discharging.
- `charge` / `capacity`: battery charge and estimated capacity in mAh.
- `left_encoder` / `right_encoder`: wheel encoder counts.

## Troubleshooting

### No COM Port Appears

- Try another micro USB cable. Many micro USB cables are charge-only.
- Try another USB port.
- Re-enter diagnostic mode, then reconnect the cable.
- Check Device Manager for "USB Serial Device".

### COM Port Appears, Then Fails To Open

Windows may show the device as `FAILED_START` after a disconnect or robot state change. Unplug and replug the USB cable, then run:

```powershell
python .\roomba980.py ports
```

### PermissionError Or Access Denied

Another process may have the COM port open. Close serial terminals, stop old scripts, then retry.

## Files

- `roomba980.py`: USB serial/Open Interface controller.
- `requirements.txt`: Python dependency lock for `pyserial`.
