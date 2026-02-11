from fastapi import FastAPI, WebSocket
from app.websocket import chat_socket
from dotenv import load_dotenv
import logging
import os

load_dotenv()

app = FastAPI()
logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


logger = logging.getLogger(__name__)

@app.websocket("/ws/chat")
async def chat(websocket : WebSocket):
    await chat_socket(websocket)    

