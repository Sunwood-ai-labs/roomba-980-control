#!/usr/bin/env python3
"""Small Roomba Open Interface controller for Windows COM ports.

Roomba OI packets are simple byte commands over serial. This script keeps the
dangerous parts conservative: it enters SAFE mode for movement and sends STOP
before closing the port.
"""

from __future__ import annotations

import argparse
import struct
import sys
import time
from dataclasses import dataclass
from typing import Callable

import serial
from serial.tools import list_ports


DEFAULT_BAUD = 57600
__version__ = "0.1.0"


@dataclass(frozen=True)
class RoombaCommand:
    name: str
    packet: bytes
    delay: float = 0.08


COMMANDS = {
    "stop": RoombaCommand("stop", bytes([128, 131, 137, 0, 0, 0, 0]), 0.1),
}


def list_serial_ports() -> int:
    ports = list(list_ports.comports())
    if not ports:
        print("No serial ports found.")
        return 1

    for port in ports:
        print(f"{port.device}\t{port.description}\t{port.hwid}")
    return 0


def open_roomba(port: str, baud: int, timeout: float = 1.0) -> serial.Serial:
    ser = serial.Serial(port=port, baudrate=baud, timeout=timeout, write_timeout=timeout)
    time.sleep(0.15)
    return ser


def send_packet(ser: serial.Serial, packet: bytes, delay: float = 0.08) -> None:
    ser.write(packet)
    ser.flush()
    time.sleep(delay)


def drive_packet(velocity_mm_s: int, radius_mm: int) -> bytes:
    if not -500 <= velocity_mm_s <= 500:
        raise ValueError("velocity must be between -500 and 500 mm/s")
    if not -2000 <= radius_mm <= 2000 and radius_mm not in (32767, -1, 1):
        raise ValueError("radius must be -2000..2000, 32767 straight, -1 clockwise, or 1 counter-clockwise")
    return bytes([137]) + struct.pack(">hh", velocity_mm_s, radius_mm)


def read_exact(ser: serial.Serial, size: int) -> bytes:
    data = ser.read(size)
    if len(data) != size:
        raise TimeoutError(f"expected {size} byte(s), got {len(data)}")
    return data


def read_packet(ser: serial.Serial, packet_id: int, size: int) -> bytes:
    send_packet(ser, bytes([142, packet_id]), 0.02)
    return read_exact(ser, size)


def sensor_u8(ser: serial.Serial, packet_id: int) -> int:
    return read_packet(ser, packet_id, 1)[0]


def sensor_i8(ser: serial.Serial, packet_id: int) -> int:
    return struct.unpack(">b", read_packet(ser, packet_id, 1))[0]


def sensor_u16(ser: serial.Serial, packet_id: int) -> int:
    return struct.unpack(">H", read_packet(ser, packet_id, 2))[0]


def sensor_i16(ser: serial.Serial, packet_id: int) -> int:
    return struct.unpack(">h", read_packet(ser, packet_id, 2))[0]


def decode_bumps(value: int) -> list[str]:
    names = []
    if value & 0x01:
        names.append("bump-right")
    if value & 0x02:
        names.append("bump-left")
    if value & 0x04:
        names.append("wheel-drop-right")
    if value & 0x08:
        names.append("wheel-drop-left")
    return names


def read_sensors(port: str, baud: int) -> None:
    reads: list[tuple[str, Callable[[serial.Serial], object], str]] = [
        ("oi_mode", lambda s: sensor_u8(s, 35), ""),
        ("bumps_wheel_drops", lambda s: sensor_u8(s, 7), "bits"),
        ("wall", lambda s: sensor_u8(s, 8), "0/1"),
        ("distance", lambda s: sensor_i16(s, 19), "mm since last read"),
        ("angle", lambda s: sensor_i16(s, 20), "deg since last read"),
        ("charging_state", lambda s: sensor_u8(s, 21), ""),
        ("voltage", lambda s: sensor_u16(s, 22), "mV"),
        ("current", lambda s: sensor_i16(s, 23), "mA"),
        ("temperature", lambda s: sensor_i8(s, 24), "C"),
        ("charge", lambda s: sensor_u16(s, 25), "mAh"),
        ("capacity", lambda s: sensor_u16(s, 26), "mAh"),
        ("left_encoder", lambda s: sensor_u16(s, 43), "counts"),
        ("right_encoder", lambda s: sensor_u16(s, 44), "counts"),
    ]

    with open_roomba(port, baud, timeout=1.0) as ser:
        send_packet(ser, bytes([128]), 0.05)
        values = []
        for name, reader, unit in reads:
            try:
                value = reader(ser)
                extra = ""
                if name == "bumps_wheel_drops":
                    decoded = decode_bumps(int(value))
                    extra = f" ({', '.join(decoded)})" if decoded else " (none)"
                values.append((name, value, unit, extra))
            except Exception as exc:
                values.append((name, f"ERROR: {exc}", unit, ""))

    width = max(len(name) for name, *_ in values)
    for name, value, unit, extra in values:
        unit_text = f" {unit}" if unit else ""
        print(f"{name:<{width}}  {value}{unit_text}{extra}")


def run_builtin(port: str, baud: int, command: str) -> None:
    cmd = COMMANDS[command]
    with open_roomba(port, baud) as ser:
        send_packet(ser, cmd.packet, cmd.delay)
    print(f"sent {command} to {port} at {baud} baud")


def run_drive(port: str, baud: int, velocity: int, radius: int, seconds: float) -> None:
    if seconds <= 0 or seconds > 10:
        raise ValueError("seconds must be > 0 and <= 10")

    with open_roomba(port, baud) as ser:
        send_packet(ser, bytes([128]))
        send_packet(ser, bytes([131]))
        send_packet(ser, drive_packet(velocity, radius))
        time.sleep(seconds)
        send_packet(ser, drive_packet(0, 0))
    print(f"drove {port} at {velocity} mm/s radius {radius} for {seconds:.2f}s")


def try_ping(port: str, baud: int) -> bool:
    try:
        with open_roomba(port, baud) as ser:
            send_packet(ser, bytes([128]))
            send_packet(ser, bytes([142, 35]))
            data = ser.read(1)
            if data:
                print(f"{port} at {baud}: got OI mode byte {data[0]}")
                return True
            print(f"{port} at {baud}: opened, but no sensor response")
            return False
    except serial.SerialException as exc:
        print(f"{port} at {baud}: {exc}")
        return False


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Control a Roomba 980 over a serial/Open Interface cable.")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument("--port", help="COM port, for example COM5")
    parser.add_argument("--baud", type=int, default=DEFAULT_BAUD, help="baud rate, defaults to 57600 for the tested Roomba 980")

    sub = parser.add_subparsers(dest="action", required=True)
    sub.add_parser("ports", help="list detected serial ports")
    sub.add_parser("ping", help="open the port and request one sensor byte")
    sub.add_parser("sensors", help="read common Roomba sensor packets")
    sub.add_parser("stop", help="send stop command")

    drive = sub.add_parser("drive", help="drive briefly in safe mode")
    drive.add_argument("--velocity", type=int, default=100, help="mm/s, -500..500")
    drive.add_argument("--radius", type=int, default=32767, help="32767 means straight")
    drive.add_argument("--seconds", type=float, default=0.5, help="duration, max 10 seconds")

    args = parser.parse_args(argv)

    if args.action == "ports":
        return list_serial_ports()

    if not args.port:
        parser.error("--port is required unless action is ports")

    if args.action == "ping":
        ok = try_ping(args.port, args.baud)
        return 0 if ok else 2

    if args.action == "sensors":
        read_sensors(args.port, args.baud)
        return 0

    if args.action == "drive":
        run_drive(args.port, args.baud, args.velocity, args.radius, args.seconds)
    else:
        run_builtin(args.port, args.baud, args.action)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))


def cli() -> int:
    """Console-script entry point."""
    return main(sys.argv[1:])
