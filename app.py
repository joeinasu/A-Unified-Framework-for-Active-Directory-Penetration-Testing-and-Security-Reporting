from flask import Flask, render_template, request
import subprocess
from main_port import *
from ldap_attack import *

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    output = None
    if request.method == "POST":
        domain = request.form.get("domain")
        dc_ip = request.form.get("dc_ip")
        username = request.form.get("username")
        password = request.form.get("password")
        full_engagement = request.form.get("full_engagement")

        if full_engagement:  # Checkbox selected
            output = "Full Engagement Mode"

            # Build command
            cmd = [
                "python3", "run_adcheck.py",
                "-d", domain,
                "--dc-ip", dc_ip,
                "-u", username,
                "-p", password,
            ]

            try:
                # Run the script and capture output
                result = subprocess.run(cmd, capture_output=True, text=True, check=False)
                output = output + "\n" + result.stdout + "\n" + result.stderr
                #print(output)
            except Exception as e:
                print(e)
                output = f"Error running script: {e}"

            # Build command - Port scan
            cmd2 = [
                "python3", "main_port.py", dc_ip
            ]

            try:
                # Run the script and capture output
                resultPort = subprocess.run(cmd2, capture_output=True, text=True, check=False)
                output =  output + "\nOpen Ports" + "\n\n" + resultPort.stdout + "\n" + resultPort.stderr
                #print(output)
            except Exception as e:
                print(e)
                output = f"Error Port running script: {e}"


            # Build command - FTP
            cmd3 = [
                "python3", "ftp.py", dc_ip, "users.txt"
            ]

            try:
                # Run the script and capture output
                resultFTP = subprocess.run(cmd3, capture_output=True, text=True, check=False)
                output =  output + "\nFTP Scan Result" + "\n\n" + resultFTP.stdout + "\n" + resultFTP.stderr
                #print(output)
            except Exception as e:
                print(e)
                output = f"Error FTP running script: {e}"

            # Build command - SMB
            cmd4 = [
                "python3", "smb_attack.py", dc_ip
            ]

            try:
                # Run the script and capture output
                resultSMB = subprocess.run(cmd4, capture_output=True, text=True, check=False)
                output =  output + "\nSMB Scan Result" + "\n\n" + resultSMB.stdout + "\n" + resultSMB.stderr
                print(output)
            except Exception as e:
                print(e)
                output = f"Error SMB running script: {e}"
            

            # Build command - LDAP

            try:
                # Run the script and capture output
                #resultSMB = subprocess.run(cmd4, capture_output=True, text=True, check=False)
                x = perform_ldap_enum(dc_ip)
                #print(x)
                
                output =  output + "\nLDAP Scan Result" + "\n" + str(x)
                print(output)
                
            except Exception as e:
                print(e)
                output = f"Error SMB running script: {e}"



        else:
            # Build command
            cmd = [
                "python3", "run_adcheck.py",
                "-d", domain,
                "--dc-ip", dc_ip,
                "-u", username,
                "-p", password,
            ]

            try:
                # Run the script and capture output
                result = subprocess.run(cmd, capture_output=True, text=True, check=False)
                output = result.stdout + "\n" + result.stderr
                print(output)
            except Exception as e:
                print(e)
                output = f"Error running script: {e}"

    return render_template("index.html", output=output)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
