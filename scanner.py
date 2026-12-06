import asyncio
from bleak import BleakScanner
from datetime import datetime
from logger import initialize_csv
from logger import log_device

async def scan_devices():
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"\n[{current_time}]")
    print("\nScanning for Bluetooth devices...\n")
    try:
        devices = await BleakScanner.discover(return_adv=True)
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

    for device, advertisement_data in devices.values():
        name = device.name or advertisement_data.local_name or "Unknown Device"

        print(f"Name: {name}")
        print(f"Address: {device.address}")
        print(f"RSSI: {advertisement_data.rssi}")
        print("-" * 40)

        log_device(
            name,
            device.address,
            advertisement_data.rssi
        )

async def main():

    initialize_csv()

    while True:
        await scan_devices()

        print("\nScanning again in 10 seconds...")
        await asyncio.sleep(10)


if __name__ == "__main__":
    asyncio.run(main())