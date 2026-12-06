import asyncio
from bleak import BleakScanner


async def scan_devices():
    print("\nScanning for Bluetooth devices...\n")

    try:
        devices = await BleakScanner.discover()
    except FileNotFoundError:
        raise SystemExit(
            "Bluetooth scanning requires an accessible system D-Bus and a running "
            "BlueZ service. This environment has no system D-Bus socket; run the "
            "scanner on a Linux host with Bluetooth enabled and D-Bus/BlueZ access."
        ) from None

    if not devices:
        print("No devices found.\n")
        return

    print(f"Found {len(devices)} device(s):\n")

    for device in devices:
        print(f"Name: {device.name}")
        print(f"Address: {device.address}")
        print("-" * 40)


async def main():
    while True:
        await scan_devices()

        print("\nScanning again in 10 seconds...")
        await asyncio.sleep(10)


if __name__ == "__main__":
    asyncio.run(main())