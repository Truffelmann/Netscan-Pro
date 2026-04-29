import sys, subprocess

class NetworkDevices: 
    pass

def main():
    test_path = sys.argv[1]
    result_path = sys.argv[2]
    IPs = get_IPs(test_path)
    counter = 1
    f = open(result_path, "a")
    for IP in IPs:
        print(f"Starting Ping test {counter} for {IP}.")
        counter +=1
        f.write(ping(IP, result_path).stdout.decode(encoding='UTF-8'))
        


def get_IPs(test_path):
    IPs = []
    with open(test_path) as f:
        for line in f:
            IPs.append(line.strip())
        return IPs

def ping(IP, result_path):
    test_case = ["/usr/bin/ping", "-c", "5", IP,]
    results = subprocess.run(test_case, capture_output=True)
    return results

def port_scan(IP):
    pass

def report():
    pass


main()
