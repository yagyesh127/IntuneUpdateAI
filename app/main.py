from fastapi import FastAPI, HTTPException
from app.graph_api import GraphAPI
from app.utils import load_env

app = FastAPI()

load_env()

graph_client = GraphAPI()


@app.get("/devices")
def get_devices():
    try:
        devices = graph_client.get_managed_devices()
        return {"devices": devices}
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))
