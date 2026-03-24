import socket
import random
import string
import platform

# Password Generator
def generate_password(length=12):
    chars = string.ascii_letters + string.digits + "!@#$%"
    return ''.join(random.choice(chars) for _ in range(length))

# Port Scanner
def scan_port(target, port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)
    result = s.connect_ex((target, port))
    if result == 0:
        print(f"Port {port} is OPEN")
    s.close()

# System Info
def system_info():
    print("System:", platform.system())
    print("Node:", platform.node())
    print("Release:", platform.release())

# Menu
print("1. Generate Password")
print("2. Scan Port")
print("3. System Info")

choice = input("Select option: ")

if choice == "1":
    print("Password:", generate_password())
elif choice == "2":
    target = input("Enter IP: ")
    port = int(input("Enter Port: "))
    scan_port(target, port)
elif choice == "3":
    system_info()
else:
    print("Invalid option")
