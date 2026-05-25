from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from typing import Optional
from datetime import datetime
import random
import uvicorn
import os

app = FastAPI(title="AI Security Monitor")

# Storage
logs = []
threats = []
alerts = []

# HTML Dashboard - Served at root
@app.get("/", response_class=HTMLResponse)
async def serve_dashboard():
    html_path = os.path.join("templates", "index.html")
    if os.path.exists(html_path):
        with open(html_path, "r", encoding="utf-8") as f:
            return f.read()
    return """
    <html>
        <head><title>Security Monitor</title></head>
        <body>
            <h1>🛡️ Security Monitor</h1>
            <p>Dashboard loading...</p>
            <button onclick="fetch('/test/generate-attack',{method:'POST'})">Generate Attack</button>
        </body>
    </html>
    """

# API Info
@app.get("/api")
async def api_info():
    return {
        "name": "AI Security Threat Monitor",
        "status": "running",
        "version": "1.0.0"
    }

# Generate Attack - THIS IS THE CRITICAL ENDPOINT
@app.post("/test/generate-attack")
async def generate_test_attack():
    """Generate random attacks from 20+ different types"""
    
    attacks = [
        # Brute Force
        {"source": "aws", "event_type": "failed_login", "details": {"attempts": 50, "user": "admin"}, "attack_name": "Brute Force Attack", "severity": "high"},
        {"source": "azure", "event_type": "failed_login", "details": {"attempts": 100, "user": "root"}, "attack_name": "Credential Stuffing", "severity": "high"},
        
        # SQL Injection
        {"source": "nginx", "event_type": "api_call", "details": {"query": "SELECT * FROM users WHERE id=1 OR 1=1"}, "attack_name": "SQL Injection", "severity": "critical"},
        {"source": "postgresql", "event_type": "query", "details": {"query": "DROP TABLE users;"}, "attack_name": "SQL Injection - DROP Table", "severity": "critical"},
        
        # Privilege Escalation
        {"source": "auth0", "event_type": "permission_change", "details": {"user": "john.doe", "new_role": "admin"}, "attack_name": "Privilege Escalation", "severity": "critical"},
        {"source": "kubernetes", "event_type": "role_binding", "details": {"role": "cluster-admin"}, "attack_name": "K8s Privilege Escalation", "severity": "critical"},
        
        # Ransomware/Malware
        {"source": "windows", "event_type": "file_encryption", "details": {"files": 1543}, "attack_name": "Ransomware Detected", "severity": "critical"},
        {"source": "linux", "event_type": "crypto_miner", "details": {"process": "xmrig", "cpu": "450%"}, "attack_name": "Cryptocurrency Miner", "severity": "high"},
        
        # Data Theft
        {"source": "aws", "event_type": "data_export", "details": {"size_gb": 500}, "attack_name": "Data Exfiltration", "severity": "critical"},
        {"source": "cloudflare", "event_type": "large_download", "details": {"bytes": 10737418240}, "attack_name": "Mass Data Download", "severity": "high"},
        
        # DDoS
        {"source": "cloudflare", "event_type": "ddos_attack", "details": {"requests_per_second": 50000}, "attack_name": "DDoS Attack", "severity": "critical"},
        {"source": "nginx", "event_type": "bot_traffic", "details": {"requests": 10000}, "attack_name": "Botnet Traffic", "severity": "medium"},
        
        # Suspicious Activity
        {"source": "cloudflare", "event_type": "request", "ip_address": "45.33.22.11", "details": {"country": "Russia"}, "attack_name": "Suspicious IP Access", "severity": "medium"},
        {"source": "aws", "event_type": "api_call", "ip_address": "94.45.12.67", "details": {"country": "North Korea"}, "attack_name": "Suspicious Geolocation", "severity": "high"},
        
        # Exploits
        {"source": "aws", "event_type": "exploit_attempt", "details": {"cve": "CVE-2024-12345"}, "attack_name": "Log4Shell Exploit", "severity": "critical"},
        {"source": "nginx", "event_type": "path_traversal", "details": {"path": "../../../etc/passwd"}, "attack_name": "Path Traversal", "severity": "high"},
    ]
    
    # Pick random attack
    attack = random.choice(attacks)
    
    # Create log
    log_entry = {
        "source": attack["source"],
        "event_type": attack["event_type"],
        "details": attack["details"],
        "timestamp": datetime.now().isoformat()
    }
    logs.append(log_entry)
    
    # Create threat
    threat = {
        "id": len(threats) + 1,
        "attack": attack["attack_name"],
        "severity": attack["severity"],
        "source": attack["source"],
        "ip_address": attack.get("ip_address", "N/A"),
        "details": attack,
        "timestamp": datetime.now().isoformat()
    }
    threats.append(threat)
    
    # Create alert
    alert = {
        "id": len(alerts) + 1,
        "message": f"🚨 {attack['attack_name']} detected",
        "severity": attack["severity"],
        "status": "active",
        "timestamp": datetime.now().isoformat()
    }
    alerts.append(alert)
    
    print(f"✅ Generated: {attack['attack_name']} ({attack['severity']})")
    
    return {
        "message": "Attack generated",
        "attack_type": attack["attack_name"],
        "severity": attack["severity"],
        "threat_detected": True
    }

# Dashboard stats
@app.get("/dashboard")
async def get_dashboard():
    severity_count = {"critical": 0, "high": 0, "medium": 0, "low": 0}
    for t in threats:
        if t["severity"] in severity_count:
            severity_count[t["severity"]] += 1
    
    attack_counts = {}
    for t in threats:
        attack_counts[t["attack"]] = attack_counts.get(t["attack"], 0) + 1
    
    return {
        "total_logs": len(logs),
        "total_threats": len(threats),
        "active_alerts": len([a for a in alerts if a["status"] == "active"]),
        "severity_breakdown": severity_count,
        "top_attacks": dict(list(sorted(attack_counts.items(), key=lambda x: x[1], reverse=True)[:5]))
    }

# Get threats
@app.get("/threats")
async def get_threats():
    return threats

# Get alerts
@app.get("/alerts")
async def get_alerts():
    return alerts

# Clear all
@app.post("/clear")
async def clear_all():
    logs.clear()
    threats.clear()
    alerts.clear()
    return {"status": "cleared"}

if __name__ == "__main__":
    print("\n" + "="*60)
    print("🛡️ AI SECURITY THREAT MONITOR - READY!")
    print("="*60)
    print("📍 Dashboard: http://localhost:8000")
    print("📖 API Docs: http://localhost:8000/docs")
    print("="*60)
    print("\n✅ SERVER RUNNING! Press Ctrl+C to stop\n")
    
    uvicorn.run(app, host="127.0.0.1", port=8000)
