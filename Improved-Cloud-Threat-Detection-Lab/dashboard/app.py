
from flask import Flask, render_template_string

app = Flask(__name__)

alerts = [
    {"type": "RDP Brute Force", "severity": "High", "ip": "192.168.1.55"},
    {"type": "PowerShell Abuse", "severity": "Medium", "ip": "10.0.0.12"},
    {"type": "Impossible Travel Login", "severity": "Critical", "ip": "172.16.0.20"}
]

HTML = '''
<!DOCTYPE html>
<html>
<head>
<title>Cloud Threat Detection Dashboard</title>
<style>
body {
    background-color: #101820;
    color: #00ff99;
    font-family: Arial;
    padding: 20px;
}
.card {
    background: #1a1a1a;
    padding: 15px;
    margin: 10px;
    border-radius: 10px;
}
</style>
</head>
<body>
<h1>Cloud Threat Detection Dashboard</h1>

{% for alert in alerts %}
<div class="card">
    <h2>{{ alert.type }}</h2>
    <p>Severity: {{ alert.severity }}</p>
    <p>Source IP: {{ alert.ip }}</p>
</div>
{% endfor %}

</body>
</html>
'''

@app.route("/")
def home():
    return render_template_string(HTML, alerts=alerts)

if __name__ == "__main__":
    app.run(debug=True)
