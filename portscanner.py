import socket
import ipaddress
from concurrent.futures import ThreadPoolExecutor
common_ports = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    80: "HTTP",
    135: "RPC",
    443: "HTTPS",
    445: "SMB",
    3389: "RDP",
}

while True:
    address = input("What IP Address do you want to scan?")
    try:
        ipaddress.ip_address(address)
        break
    except ValueError:
        print("Please enter a valid IP Address.")
start = input("Which port do you want to start scanning from?: ")
end = input("Which port do you want to end at?: ")
while not start.isdigit():
    start = input("Ports can only have numbers please try again.\nWhich port do you want to start scanning from?:")
start = int(start)
while not end.isdigit():
    end = input("Ports can only have numbers please try again.\nWhich port do you want to end at?:")
end = int(end)


open_ports =[]

def scan_port(port):    
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(0.5)
        result = s.connect_ex((address, port))
    service = common_ports.get(port, "unknown")
    if result == 0:
        open_ports.append((port, service))
    
with ThreadPoolExecutor(max_workers=150) as executor:
    executor.map(scan_port, range(start,end + 1))
sorted_ports = sorted(open_ports)
for port, service in sorted_ports:
    print(f"Port {port} {service} is open")