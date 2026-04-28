import sys, sub

def main():
    file_path = sys.argv[1]
    ips = get_ips(file_path)
    counter = 1
    for ip in ips:
        print(f"{counter}: {ip}")
        counter +=1
        ping(ip)

def get_ips(file_path):
    ips = []
    with open(file_path) as f:
        for ip in f:
            ips.append(ip)
        return ips

def ping(ip):
    os.system(f'ping -c 5 {ip} > results.txt 2>&1')

def ssh(ip):
    os.system(f'nc {ip} 22')
main()
