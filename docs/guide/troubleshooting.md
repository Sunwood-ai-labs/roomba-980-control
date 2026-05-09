# Troubleshooting

## No COM Port Appears

- Confirm the cable supports data, not only charging.
- Try another USB port.
- Re-enter the Roomba diagnostic mode and reconnect USB.
- Check Windows Device Manager for "USB Serial Device".

## The Port Fails To Open

Windows may keep a stale device state after a disconnect. Unplug and replug the cable, then run:

```powershell
roomba980 ports
```

## Access Is Denied

Another process may have the COM port open. Close serial terminals, previous scripts, and vendor tools before retrying.

## Ping Opens The Port But Gets No Response

Check the baud rate. The verified Roomba 980 used `57600`:

```powershell
roomba980 --port COM5 --baud 57600 ping
```
