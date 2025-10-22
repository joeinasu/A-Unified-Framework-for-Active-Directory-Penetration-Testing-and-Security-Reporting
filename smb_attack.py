import subprocess
import json
import socket
import sys
from pathlib import Path

def is_port_open(ip, port):
    try:
        with socket.create_connection((ip, port), timeout=2):
            return True
    except Exception:
        return False

def check_anonymous_login(ip):
    try:
        result = subprocess.run(["smbclient", "-L", ip, "-N"], capture_output=True, text=True)
        allowed = "Sharename" in result.stdout
        return {
            "anonymous_login_allowed": allowed,
            "output": result.stdout.strip()
        }
    except Exception as e:
        return {
            "anonymous_login_allowed": False,
            "output": str(e)
        }

def enumerate_shares(ip):
    try:
        result = subprocess.run(["smbclient", "-L", ip, "-N"], capture_output=True, text=True)
        shares = []
        for line in result.stdout.splitlines():
            if any(word in line for word in ["Disk", "IPC"]):
                shares.append(line.strip())
        return shares
    except Exception as e:
        return [str(e)]

def host_os_guess(ip):
    try:
        result = subprocess.run(["nmap", "-O", ip], capture_output=True, text=True)
        output = result.stdout.strip().splitlines()
        os_info = [line for line in output if "OS details" in line or "Running:" in line]
        return os_info
    except Exception as e:
        return [str(e)]

def check_eternalblue(ip):
    try:
        result = subprocess.run(["nmap", "-p", "445", "--script", "smb-vuln-ms17-010", ip], capture_output=True, text=True)
        filtered = [line for line in result.stdout.strip().splitlines()
                    if not line.startswith("Starting Nmap") and not line.startswith("Nmap done")]
        return {"output": filtered}
    except Exception as e:
        return {"output": [str(e)]}

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 smb.py <target_ip>")
        sys.exit(1)

    ip = sys.argv[1]

    results = {
        "smb_port_open": is_port_open(ip, 445),
        "anonymous_login": check_anonymous_login(ip),
        "share_enumeration": enumerate_shares(ip),
        "host_enumeration": host_os_guess(ip),
        "eternalblue_check": check_eternalblue(ip)
    }

    output_path = Path("smb_final_attack_cleaned.json")
    with output_path.open("w") as f:
        json.dump(results, f, indent=4)

    #print(f"\n Results saved to: {output_path.resolve()}")
    print(results)

if __name__ == "__main__":
    main()
