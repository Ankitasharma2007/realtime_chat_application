from app.database import db
from datetime import datetime
from fastapi import WebSocket,WebSocketDisconnect

async def chat_socket(websocket: WebSocket):
    await websocket.accept()
    try:
        while True :
            data = await websocket.receive_json()

            message = {
                "client id" : data["client_id"],
                "content" : data["content"],
                "timestamp" : datetime.utcnow()
             }
            
            await db.messages.insert_one(message)

            message = {
                "client id" : data["client_id"],
                "content" : data["content"],
                "timestamp" : str(datetime.utcnow())
             }

            await websocket.send_json(message)

    except WebSocketDisconnect:
        print("client disconnect")