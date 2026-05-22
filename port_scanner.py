import socket

target = input(" please enter a website or IP ")

ports = [21, 22, 23, 25, 53, 80, 1433, 1521, 3306, 8080]

print(f"\nScanning target for open ports {target}....\n")

for port in ports:
    s = socket.socket()
    s.settimeout(1)

    res = s.connect_ex((target, port))

    if res == 0:
        print(f"[PORT] port: {port} OPEN")
    s.close()
