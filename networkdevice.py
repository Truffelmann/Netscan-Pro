import subprocess, socket

class NetworkDevice: 
    def __init__(self, IP):
        self.IP = IP
        self.hostname = None
        self.status = None
        self.ssh_status = None
        self.http_status = None

    def __str__(self):
        return f"Host: {self.hostname} - {self.IP}: \nStatus: {self.status} - SSH: {self.ssh_status} - HTTP: {self.http_status}\n \n"

    def ping(self):
        test_case = ["/usr/bin/ping", "-c", "5", self.IP]
        results = subprocess.run(test_case, capture_output=True, text=True)
        if results.returncode == 0:
            self.status = "Online"
        else:
            self.status = "Offline"
        return results.stdout

    def get_device_hostname(self):
        #Error Handling!
        Device = socket.gethostbyaddr(self.IP)
        hostname, aliaslist, ipaddrlist = Device
        self.hostname = hostname
        return hostname

    def port_scan(self):
        Socket = socket.socket(family=socket.AF_INET, type=socket.SOCK_STREAM, proto=0, fileno=None)
        ssh_result = Socket.connect_ex((self.IP, 22))
        Socket.close()
        http_result = Socket.connect_ex((self.IP, 80))
        Socket.close()
        if ssh_result == 0:
            self.ssh_status = "Open"
        else:
            self.ssh_status = "Closed/Filtered"
        if http_result == 0:
            self.http_status = "Open"
        else:
            self.http_status = "Closed/Filtered"
        return f"SSH Port: {self.ssh_status} - HTTP Port: {self.http_status}"

