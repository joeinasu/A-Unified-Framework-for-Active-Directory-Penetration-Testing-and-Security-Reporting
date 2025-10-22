import subprocess
import json
import sys
import re

# Define the specific ports to scan
AD_PORTS = [
    21, 53, 80, 88, 135, 139, 389, 445,
    464, 593, 636, 3268, 3269
]

def scan_ports(ip):
    port_list = ",".join(map(str, AD_PORTS))
    print(f"[+] Scanning selected AD ports on {ip}...")

    try:
        result = subprocess.run(
            ["nmap", "-Pn", "-p", port_list, "--open", ip],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )

        if result.returncode != 0:
            print("[!] Nmap scan failed:")
            print(result.stderr)
            return None

        return result.stdout
    except Exception as e:
        print(f"[!] Error running Nmap: {e}")
        return None

def parse_nmap_output(output):
    ports = {}

    for line in output.splitlines():
        match = re.match(r"^(\d+)/tcp\s+open\s+(\S+)", line)
        if match:
            port, service = match.groups()
            ports[int(port)] = service

    return ports

def save_to_json(data, filename="ports.json"):
    with open(filename, "w") as f:
        json.dump(data, f, indent=4)
    print(f"[+] Results saved to {filename}")

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main-engine.py <target_ip>")
        sys.exit(1)

    ip = sys.argv[1]
    output = scan_ports(ip)

    if output:
        ports = parse_nmap_output(output)
        # save_to_json(ports)
        print(ports)

    return ports

if __name__ == "__main__":
    main()