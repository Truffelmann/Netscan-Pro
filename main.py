import sys, subprocess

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
        for line in f:
            ips.append(line.strip())
        return ips

def ping(ip):
    test_case = ["/usr/bin/ping", "-c", "5", ip]
    print(test_case)
    results = subprocess.run(test_case)

def ssh(ip):
    pass

main()
