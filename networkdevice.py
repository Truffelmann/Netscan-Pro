import subprocess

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

    def port_scan(self):
        ssh_test = ["/usr/bin/nc", "-z", self.IP, "22"]
        http_test = ["/usr/bin/nc", "-zw", "2", self.IP, "80"]
        ssh_result = subprocess.run(ssh_test, capture_output=True, text=True)
        http_result = subprocess.run(http_test, capture_output=True, text=True)
        if ssh_result.returncode == 0:
            self.ssh_status = "Open"
        else:
            self.ssh_status = "Failed"
        if http_result.returncode == 0:
            self.http_status = "Open"
        else:
            self.http_status = "Closed/Failed"
        return ssh_result.stdout + http_result.stdout

    def get_device_hostname(self):
        return "None"