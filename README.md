# Bluetooth-Proximity-Trigger
Peer to peer discovery without Wi-Fi routing with contact tracing.

## Requirements

- Python 3.10 or newer
- A computer with Bluetooth hardware
- Bluetooth enabled in the operating system

This is a Python application. PowerShell is only needed to run commands on Windows.

## Running on Windows with PowerShell

Open PowerShell and change to the project directory:

```powershell
cd C:\path\to\Bluetooth-Proximity-Trigger
```

Create and activate a virtual environment:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If script execution is disabled, allow scripts for the current PowerShell process:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

Install the dependencies:

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Start the Bluetooth scanner:

```powershell
python .\scanner.py
```

The scanner requires access to the local Bluetooth adapter. In this Codespace/container, Bluetooth hardware is not directly accessible; run it in PowerShell on a Windows computer with Bluetooth enabled.

To view the dashboard, open another PowerShell terminal and activate the environment there:

```powershell
cd C:\path\to\Bluetooth-Proximity-Trigger
.\.venv\Scripts\Activate.ps1
python .\dashboard.py
```

Then open <http://127.0.0.1:5000> in your browser.

## Running on Linux

Create a virtual environment and install the dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Start the scanner:

```bash
python scanner.py
```

For Bluetooth scanning on Linux, the system needs a working Bluetooth adapter, a running BlueZ service, and access to D-Bus.

Start the dashboard in a separate terminal:

```bash
source .venv/bin/activate
python dashboard.py
```

## Running on macOS

Install Python 3 if it is not already available:

```bash
brew install python
```

Open Terminal and change to the project directory:

```bash
cd /path/to/Bluetooth-Proximity-Trigger
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the dependencies:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Start the Bluetooth scanner:

```bash
python scanner.py
```

The scanner uses the macOS Bluetooth adapter through Python's Bleak package. macOS may ask you to grant Bluetooth access to your terminal or Python. Allow the permission in **System Settings > Privacy & Security > Bluetooth**, then open a new terminal and try again if needed.

Run the dashboard in another Terminal window:

```bash
cd /path/to/Bluetooth-Proximity-Trigger
source .venv/bin/activate
python dashboard.py
```

Then open <http://127.0.0.1:5000> in your browser.
