import os
import subprocess
import uvicorn
from fastapi import FastAPI, BackgroundTasks, status
from pydantic import BaseModel
from typing import List, Dict
from dotenv import load_dotenv

# Load the .env file
env_path = os.path.expanduser("~/pyats-lab/.env")
load_dotenv(env_path)

listener_app = FastAPI()

# Pydantic models to strictly parse the incoming Alertmanager JSON schema
class Alert(BaseModel):
    status: str
    labels: Dict[str, str]
    annotations: Dict[str, str]

class AlertmanagerWebhook(BaseModel):
    status: str
    alerts: List[Alert]

def run_pyats_job(device_name: str, interface: str):
    """
    Executes the pyATS job via a safe CLI subprocess, passing 
    the device and interface details dynamically as environment variables.
    """
    print(f"🚀 Launching pyATS remediation job for {device_name} on {interface}...")
    try:
        # Calls 'pyats run job' and passes the runtime arguments
        result = subprocess.run(
            [
                "pyats", "run", "job", "interface_remediation_job.py"
            ],
            env={
                **os.environ,  # Inherit existing env variables like PATH
                "TARGET_DEVICE": device_name,
                "TARGET_INTERFACE": interface,
            },
            capture_output=True,
            text=True,
            check=True
        )
        print("✅ pyATS Job Completed Successfully. Output:\n", result.stdout)
    except subprocess.CalledProcessError as e:
        print(f"❌ pyATS Job Failed (Exit Code {e.returncode}). Error:\n", e.stderr)

@listener_app.post("/webhook", status_code=status.HTTP_202_ACCEPTED)
async def handle_webhook(payload: AlertmanagerWebhook, background_tasks: BackgroundTasks):
    """
    Receives alerts from Prometheus Alertmanager.
    Filters for 'NetworkInterfaceDown' and hands execution off to a background thread.
    """
    for alert in payload.alerts:
        if alert.labels.get("alertname") == "NetworkInterfaceDown" and alert.status == "firing":
            device = alert.labels.get("instance")
            interface = alert.labels.get("ifName")
            
            if device and interface:
                # Hand off to background tasks so FastAPI responds immediately (prevents webhook timeout)
                background_tasks.add_task(run_pyats_job, device, interface)
                return {"status": "triggered", "message": f"Job queued for {device} {interface}"}
                
    return {"status": "ignored", "message": "No actionable firing interface alerts found."}

# This block embeds uvicorn directly inside the script
if __name__ == "__main__":
    print("Starting Webhook Server...")
    uvicorn.run(
        "listener_app:listener_app", 
        host="0.0.0.0", 
        port=8000, 
        reload=True  # Auto-reloads code changes during development
    )
