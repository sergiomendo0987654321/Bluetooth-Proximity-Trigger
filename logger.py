import os
import csv
from datetime import datetime

CSV_FILE = "contacts.csv"

def initialize_csv():
    if not os.path.exists(CSV_FILE) or os.path.getsize(CSV_FILE) == 0:
        with open(CSV_FILE, mode="w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([
                "Timestamp",
                "Name",
                "Address",
                "RSSI"
            ])

def log_device(name, address, rssi):

    timestamp = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )
    
    print(f"LOGGED: {name} | {address} | {rssi}")

    with open(CSV_FILE, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            timestamp,
            name,
            address,
            rssi
        ])