# main.py
from fastapi import FastAPI, WebSocket
import cv2
import base64
import numpy as np
# Import your existing modules: canvas, hand_tracking, config
from canvas import Canvas
from hand_tracking import HandDetector

app = FastAPI()
painter = Canvas()
detector = HandDetector()

@app.websocket("/ws/paint")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    while True:
        data = await websocket.receive_text()
        # Decode base64 frame from frontend
        # Run hand_tracking and painter.draw logic
        # Encode back to base64 and send
        await websocket.send_text(encoded_frame)