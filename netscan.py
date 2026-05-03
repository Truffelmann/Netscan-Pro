import sys
from networkdevice import NetworkDevice

def main():
    test_path = sys.argv[1]
    result_path = sys.argv[2]
    devices = get_device_ip(test_path)
    with open(result_path, "w") as f:
        for device_obj in devices.values():
            tests(device_obj)
            print(str(device_obj))
            f.write(str(device_obj))
            

def get_device_ip(test_path):
    devices = {}
    with open(test_path) as f:
        for line in f:
            IP = line.strip()
            if IP:
              devices[IP] = NetworkDevice(IP)
    return devices

def tests(device_obj):
    with open("tests.log", "a") as f:
        print(f"============ {device_obj} ============\n")
        print("Starting Ping test\n")
        f.write(device_obj.ping())
        print("Starting Hostname scan\n")
        f.write(device_obj.get_device_hostname())
        print("Starting Port SSH and HHTP port scan\n")
        f.write(device_obj.port_scan())

main()
