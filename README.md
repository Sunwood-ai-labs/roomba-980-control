<div align="center">
  <img src="docs/public/roomba-980-control.svg" alt="Roomba 980 Control icon" width="112">
  <h1>Roomba 980 Control</h1>
  <p>Windows-friendly Python tools for controlling an iRobot Roomba 980 over its micro USB serial/Open Interface connection.</p>
</div>

<p align="center">
  <a href="README.ja.md">日本語</a> | <strong>English</strong>
</p>

<p align="center">
  <a href="https://github.com/Sunwood-ai-labs/roomba-980-control/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/Sunwood-ai-labs/roomba-980-control/actions/workflows/ci.yml/badge.svg"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-green.svg"></a>
  <img alt="Python" src="https://img.shields.io/badge/python-3.10%2B-blue.svg">
  <img alt="Platform" src="https://img.shields.io/badge/platform-Windows-lightgrey.svg">
</p>

## 🚦 Overview

`roomba-980-control` is a compact command-line helper for the Roomba Open Interface over a Windows COM port. It was created from a verified USB serial workflow on a Roomba 980 and focuses on short, conservative commands that are easy to inspect.

Tested hardware and connection:

- Roomba 980 connected with a data-capable micro USB cable
- Windows PowerShell
- Python 3.12
- `pyserial`
- USB serial port detected as `COM5`
- Open Interface baud rate: `57600`

## ⚠️ Safety First

Start with the robot lifted slightly off the floor, or place it where a short movement cannot pull the USB cable. The drive command enters Safe mode, moves briefly, and sends a stop packet before closing the port, but the robot is still a physical machine.

Keep movement tests short until you trust the cable routing and know how the robot responds.

## 📦 Installation

Install from this repository:

```powershell
git clone https://github.com/Sunwood-ai-labs/roomba-980-control.git
cd roomba-980-control
python -m pip install -e .
```

For a minimal dependency install without the console command:

```powershell
python -m pip install -r requirements.txt
```

## 🔌 Connect The Robot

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
roomba980 ports
```

Expected working example:

```text
COM5    USB Serial Device (COM5)    USB VID:PID=27A6:0002 ...
```

## ✅ Verify Open Interface

Ping the robot:

```powershell
roomba980 --port COM5 ping
```

On the tested robot, this returned:

```text
COM5 at 57600: got OI mode byte 1
```

On this robot, `57600` was the verified baud rate. You can override it with `--baud` if your setup differs.

## 🎮 Commands

Read common sensor packets:

```powershell
roomba980 --port COM5 sensors
```

Move forward very briefly:

```powershell
roomba980 --port COM5 drive --velocity 100 --radius 32767 --seconds 0.6
```

Move backward very briefly:

```powershell
roomba980 --port COM5 drive --velocity -100 --radius 32767 --seconds 0.6
```

Stop:

```powershell
roomba980 --port COM5 stop
```

You can also run the script directly:

```powershell
python .\roomba980.py --port COM5 sensors
```

## 📊 Sensor Output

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

## 🧪 Development

Install the package with test dependencies:

```powershell
python -m pip install -e ".[test]"
python -m pytest
```

The automated tests cover command encoding and CLI parsing that do not require a connected robot. Hardware behavior should still be checked on a safe bench before trusting movement commands.

## 🛠️ Troubleshooting

### No COM Port Appears

- Try another micro USB cable. Many micro USB cables are charge-only.
- Try another USB port.
- Re-enter diagnostic mode, then reconnect the cable.
- Check Device Manager for "USB Serial Device".

### COM Port Appears, Then Fails To Open

Windows may show the device as `FAILED_START` after a disconnect or robot state change. Unplug and replug the USB cable, then run:

```powershell
roomba980 ports
```

### PermissionError Or Access Denied

Another process may have the COM port open. Close serial terminals, stop old scripts, then retry.

## 📁 Repository Layout

- `roomba980.py`: USB serial/Open Interface controller.
- `requirements.txt`: Minimal runtime dependency file for `pyserial`.
- `pyproject.toml`: Installable package metadata and console command.
- `tests/`: Hardware-free tests for packet encoding and CLI behavior.
- `docs/`: VitePress documentation site source.

## 📄 License

MIT License. See [LICENSE](LICENSE).
