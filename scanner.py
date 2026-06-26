import socket

def scan_ports(target, start_port, end_port):
    print(f"\nScanning {target} from port {start_port} to {end_port}...")
    print("-" * 40)
    
    open_ports = []
    
    for port in range(start_port, end_port + 1):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)  # wait max 0.5 seconds per port
        
        result = sock.connect_ex((target, port))
        
        if result == 0:
            print(f"  [OPEN] Port {port}")
            open_ports.append(port)
        
        sock.close()
    
    print("-" * 40)
    print(f"Scan complete. {len(open_ports)} open ports found.")

# --- Run it ---
target = input("Enter IP or hostname to scan: ")
scan_ports(target, 1, 1024)
