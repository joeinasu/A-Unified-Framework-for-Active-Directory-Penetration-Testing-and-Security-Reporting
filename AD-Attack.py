from flask import Flask, render_template_string, request, redirect, url_for
import subprocess
from adcheck.app import *

app = Flask(__name__)

form_template = """
<!DOCTYPE html>
<html>
<head>
    <title>AD Engagement Interface</title>
</head>
<body>
    <h2>Active Directory Attack Interface</h2>
    <form method="post" action="/run">
        <label for="dc_ip">Domain Controller IP:</label>
        <input type="text" id="dc_ip" name="dc_ip" required><br><br>

        <label for="domain_name">Domain Name:</label>
        <input type="text" id="domain_name" name="domain_name" required><br><br>

        <label for="username">Username:</label>
        <input type="text" id="username" name="username" required><br><br>

        <label for="password">Password:</label>
        <input type="password" id="password" name="password" required><br><br>

        <label for="full_mode">Full Engagement Mode:</label>
        <input type="checkbox" id="full_mode" name="full_mode"><br><br>

        <input type="submit" value="Run Attack">
    </form>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(form_template)

@app.route('/run', methods=['POST'])
def run_attack():
    dc_ip = request.form['dc_ip']
    domain = request.form['domain_name']
    user = request.form['username']
    password = request.form['password']
    full_mode = 'full_mode' in request.form

    command2 = [
        "python3", "run.py", dc_ip
    ]

    if full_mode:
        command2.append("--full")

    try:
        subprocess.run(command, check=True)
        return redirect(url_for('static', filename='results/report.html'))
    except subprocess.CalledProcessError as e:
        return f"<h3>Error occurred while executing the script:<br>{e}</h3>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
