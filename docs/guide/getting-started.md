# Getting Started

## Requirements

- Windows with PowerShell
- Python 3.10 or newer
- A data-capable micro USB cable
- A Roomba 980 that can expose a USB serial device

The verified setup used `COM5` at `57600` baud.

## Install

```powershell
git clone https://github.com/Sunwood-ai-labs/roomba-980-control.git
cd roomba-980-control
python -m pip install -e .
```

## Find The COM Port

```powershell
roomba980 ports
```

If no port appears, use a data-capable cable and reconnect the robot while it is in diagnostic mode.

## First Ping

```powershell
roomba980 --port COM5 ping
```

A working connection returns one Open Interface mode byte, for example:

```text
COM5 at 57600: got OI mode byte 1
```

## Safety Check

Before running a drive command, lift the robot slightly or place it where a short movement cannot pull the USB cable.
