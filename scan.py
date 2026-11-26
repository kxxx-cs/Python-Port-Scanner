import socket

target = input("Enter target IP or domain: ")

start_port = int(input("Enter starting port: "))
end_port = int(input("Enter ending port: "))

# Resolve hostname to IP address
target_ip = socket.gethostbyname(target)

print(f"\nScanning target: {target_ip}")
print("-" * 40)

for port in range(start_port, end_port + 1):

    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.5)

    result = s.connect_ex((target_ip, port))

    if result == 0:
        print(f"[+] Port {port} is OPEN")

    s.close()

print("\nScan completed.")