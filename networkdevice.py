import subprocess, socket

class NetworkDevice: 
    def __init__(self, IP):
        self.IP = IP
        self.hostname = None
        self.status = None
        self.ssh_status = None
        self.http_status = None

    def __str__(self):
        return f"Host: {self.hostname} - {self.IP}: \nStatus: {self.status} - SSH: {self.ssh_status} - HTTP: {self.http_status}\n"

    def ping(self):
        test_case = ["/usr/bin/ping", "-c", "5", self.IP]
        results = subprocess.run(test_case, capture_output=True, text=True)
        if results.returncode == 0:
            self.status = "Online"
        else:
            self.status = "Offline"
        return results.stdout

    def get_device_hostname(self):
        if self.status != "Online":
            self.hostname = "Offline"
            return "Device is offline, skipping hostname lookup\n"
        else:
            try:
                Device = socket.gethostbyaddr(self.IP)
                hostname, aliaslist, ipaddrlist = Device
                self.hostname = hostname
                return f"Hostname found: {self.hostname}\n"
            except Exception as e:
                self.hostname = "Unknown"
                return f"Hostname lookup failed: {str(e)}\n"




    def port_scan(self):
        ssh_s = socket.socket(family=socket.AF_INET, type=socket.SOCK_STREAM, proto=0, fileno=None)
        ssh_s.settimeout(2)
        ssh_result = ssh_s.connect_ex((self.IP, 22))
        ssh_s.close()
        http_s = socket.socket(family=socket.AF_INET, type=socket.SOCK_STREAM, proto=0, fileno=None)
        http_s.settimeout(2)
        http_result = http_s.connect_ex((self.IP, 80))
        http_s.close()
        if ssh_result == 0:
            self.ssh_status = "Open"
        else:
            self.ssh_status = "Closed/Filtered"
        if http_result == 0:
            self.http_status = "Open"
        else:
            self.http_status = "Closed/Filtered"
        return f"SSH Port: {self.ssh_status}\nHTTP Port: {self.http_status}"

   
