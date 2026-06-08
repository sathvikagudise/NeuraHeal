import json
import time
import threading
from flask import Flask, jsonify, render_template, request
from engine import AutoHealingEngine

app = Flask(__name__)

engine = AutoHealingEngine()
cycle_history = {"metrics": [], "anomalies": [], "risks": [], "healing_actions": [], "timestamps": []}
monitor_thread = None
monitor_running = False

def run_cycle():
    df = engine.generate_metrics()
    engine.update_history(df)
    log_count_before = len(engine.logs)
    df = engine.detect_anomalies(df)
    risks = engine.predict_risks()

    new_logs = engine.logs[log_count_before:]

    anomalies = []
    for _, row in df.iterrows():
        if row["Anomaly"] == -1:
            issues = []
            if row["CPU"] > 80: issues.append("High CPU Usage")
            if row["Memory"] > 80: issues.append("High Memory Usage")
            if row["Errors"] > engine.error_threshold: issues.append("High Error Rate")
            actions = []
            for log_entry in new_logs:
                if log_entry.get("server") == row["Server"]:
                    actions = log_entry.get("actions", [])
                    break
            anomalies.append({
                "server": row["Server"], "cpu": row["CPU"],
                "memory": row["Memory"], "errors": row["Errors"],
                "issues": issues, "actions": actions
            })

    metrics = df.to_dict(orient="records")
    cycle_history["metrics"].append(metrics)
    cycle_history["anomalies"].append(anomalies)
    cycle_history["risks"].append(risks)
    cycle_history["healing_actions"].append(new_logs)
    cycle_history["timestamps"].append(time.strftime("%H:%M:%S"))

    if len(cycle_history["timestamps"]) > 50:
        for k in cycle_history:
            cycle_history[k] = cycle_history[k][-50:]

    return {"metrics": metrics, "anomalies": anomalies, "risks": risks, "healing": new_logs}

def monitor_loop(interval=2):
    global monitor_running
    while monitor_running:
        try:
            run_cycle()
        except Exception as e:
            print(f"Cycle error: {e}")
        time.sleep(interval)

@app.route("/")
def landing():
    return render_template("landing.html")

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

@app.route("/api/cycle", methods=["POST"])
def api_cycle():
    result = run_cycle()
    return jsonify(result)

@app.route("/api/start", methods=["POST"])
def api_start():
    global monitor_thread, monitor_running
    if monitor_running:
        return jsonify({"status": "already running"})
    monitor_running = True
    interval = request.json.get("interval", 2) if request.json else 2
    monitor_thread = threading.Thread(target=monitor_loop, args=(interval,), daemon=True)
    monitor_thread.start()
    return jsonify({"status": "started", "interval": interval})

@app.route("/api/stop", methods=["POST"])
def api_stop():
    global monitor_running
    monitor_running = False
    return jsonify({"status": "stopped"})

@app.route("/api/status")
def api_status():
    return jsonify({"running": monitor_running, "cycles": len(cycle_history["timestamps"])})

@app.route("/api/history")
def api_history():
    return jsonify(cycle_history)

@app.route("/api/logs")
def api_logs():
    logs = []
    if hasattr(engine, "logs"):
        logs = engine.logs[-50:]
    return jsonify(logs)

@app.route("/api/reset", methods=["POST"])
def api_reset():
    global engine, monitor_running
    monitor_running = False
    for k in cycle_history:
        cycle_history[k] = []
    engine = AutoHealingEngine()
    return jsonify({"status": "reset"})

if __name__ == "__main__":
    print("Starting Auto-Healing AI Web Dashboard at http://127.0.0.1:5000")
    app.run(debug=True, threaded=True)
