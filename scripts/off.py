import os
import sys
import tinytuya

def main():
    if len(sys.argv) != 2:
        print("Usage: python start.py <DEVICE_NAME>")
        sys.exit(1)

    device_name = sys.argv[1].upper()  # e.g., PRINTER

    dev_id = os.getenv(f"DEV_ID_{device_name}")
    dev_ip = os.getenv(f"DEV_IP_{device_name}")
    dev_key = os.getenv(f"DEV_KEY_{device_name}")

    if not dev_id or not dev_ip or not dev_key:
        print(f"Device environment variables missing for {device_name}")
        sys.exit(1)

    # Connect to device
    d = tinytuya.OutletDevice(dev_id=dev_id, address=dev_ip, local_key=dev_key, version=3.3)

    # Get Status
    status = d.status()
    print(f'status() result: {status}')

    # Turn Off
    d.turn_off()
    print(f"{device_name} turned on")

if __name__ == "__main__":
    main()
