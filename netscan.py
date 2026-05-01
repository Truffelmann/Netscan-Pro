import sys, subprocess
from networkdevice import NetworkDevice

def main():
    test_path = sys.argv[1]
    result_path = sys.argv[2]
    devices = get_device_ip(test_path)
    with open(result_path, "a") as f:
        for key_ip, device_obj in devices.items():
            print(f"Starting Ping test for {key_ip}.")
            results = ping(key_ip)
            if results.returncode == 0:
                device_obj.status = "Online"
            else:
                device_obj.status = "Offline"
            print(results.stdout)
            f.write(results.stdout)

def get_device_ip(test_path):
    devices = {}
    with open(test_path) as f:
        for line in f:
            IP = line.strip()
            if IP:
              devices[IP] = NetworkDevice(IP,None,None)
    return devices

def ping(IP):
    test_case = ["/usr/bin/ping", "-c", "5", IP]
    results = subprocess.run(test_case, capture_output=True, text=True)
    #Check Statua according to ping reachability
    return results

def port_scan(IP):
    pass
    #Use nc to check port 22(SSH)

def get_device_hostname(IP):
def report():
    pass
    # Create a proper formating for a nice readable text.


main()
