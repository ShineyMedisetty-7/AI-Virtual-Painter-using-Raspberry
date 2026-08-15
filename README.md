# AI Virtual Painter Pro 🎨

An advanced Computer Vision application that enables real-time interaction with a digital canvas using hand gestures and AI shape recognition.

## 🚀 Features
- **Gesture Control**: Draw, erase, and change brush sizes using natural hand gestures.
- **AI-Powered**: Real-time shape recognition (Circle, Square, Rectangle).
- **Multimodal**: Integrated voice commands for seamless UI control.
- **Professional UX**: Transparent background exports, color palette, and dynamic thickness.

## 🛠 Tech Stack
- **Languages**: Python 3.10
- **Computer Vision**: OpenCV, MediaPipe
- **Backend/Web**: FastAPI, Streamlit
- **Deployment**: Docker, WebRTC

## 📦 Project Structure
- `app.py`: Main orchestration engine.
- `canvas.py`: Core drawing logic and state management.
- `hand_tracking.py`: MediaPipe-based hand detection pipeline.
- `voice.py`: Speech recognition integration.
- `web_app.py`: Streamlit-based web interface.
qqq
## 💻 Installation
1. Clone the repository.
2. Install dependencies: `pip install -r requirements.txt`
3. Run the application: `python app.py`