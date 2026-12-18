from fastapi import FastAPI, WebSocket
from fastapi.middleware.cors import CORSMiddleware
from app.core.database import check_db_connection

app = FastAPI(title="StockSentry AI API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"service": "StockSentry AI", "status": "online"}

@app.get("/health")
def health():
    try:
        db_ok = check_db_connection()
    except Exception:
        db_ok = False
    return {"api": "ok", "database": "ok" if db_ok else "not_connected"}

@app.websocket("/ws/alerts")
async def alerts_socket(websocket: WebSocket):
    await websocket.accept()
    await websocket.send_json({"message": "Connected to StockSentry AI live alerts"})
    await websocket.close()
