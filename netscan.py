import sys, json
from networkdevice import NetworkDevice

def main():
    if len(sys.argv) != 3:
        print("Usage: python3 netscan.py <test-path> <result-path>")
        sys.exit(1)    
    
    test_path = sys.argv[1]
    result_path = sys.argv[2]
    devices = get_device_ip(test_path)
    with open("tests.log", "w") as log, open(result_path, "w") as r:
        for device_obj in devices.values():
            tests(device_obj, log)
            print(str(device_obj))
            r.write(f"{str(device_obj)}\n")
            

def get_device_ip(test_path):
    devices = {}
    with open(test_path) as f:
        device_list = json.load(f)
        for device in device_list:
            devices[device["IP"]] = NetworkDevice(device["IP"])
    return devices

def tests(device_obj, log):
        print(f"============ {device_obj.IP} ============")
        log.write(f"============ {device_obj.IP} ============\n")
        print("Start Ping test")
        log.write(device_obj.ping())
        print("Start Hostname scan")            
        log.write(device_obj.get_device_hostname())
        print("Start SSH and HHTP port scan\n")
        log.write(f"{device_obj.port_scan()}\n\n")

main()
