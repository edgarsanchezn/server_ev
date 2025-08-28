from flask import Flask, request
from script_runner import ScriptRunner

app = Flask(__name__)

@app.route("/")
def hello_world():
    return "<p>Hello, World!</p>"

@app.route("/ping")
def ping():
    ip = request.args.get("ip")
    if not ip:
        return "Missing 'ip' parameter", 400
    output = ScriptRunner.run_command(f"ping {ip} -n 2")
    return f"<pre>{output}</pre>"

# Example usage:
# Visit http://localhost:5000/ping?ip=8.8.8.8

if __name__ == '__main__':
    app.run(debug=True)