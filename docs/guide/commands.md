# Command Reference

## List Ports

```powershell
roomba980 ports
```

Prints detected serial ports with device name, description, and hardware ID.

## Ping

```powershell
roomba980 --port COM5 ping
```

Starts Open Interface mode and reads packet `35`, the current OI mode.

## Read Sensors

```powershell
roomba980 --port COM5 sensors
```

Reads common packets such as bumps, wall, distance, angle, voltage, current, charge, and wheel encoders.

## Drive Briefly

```powershell
roomba980 --port COM5 drive --velocity 100 --radius 32767 --seconds 0.6
```

The command validates velocity, radius, and duration. Duration must be greater than `0` and no more than `10` seconds.

Useful radius values:

- `32767`: straight
- `-1`: clockwise in place
- `1`: counter-clockwise in place
- `-2000..2000`: turn radius in millimeters

## Stop

```powershell
roomba980 --port COM5 stop
```

Sends a conservative stop packet.
