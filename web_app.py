# web_app.py
import streamlit as st
from streamlit_webrtc import webrtc_streamer

st.title("AI Virtual Painter Pro - Web")
webrtc_streamer(key="painter", video_processor_factory=VideoProcessor)