# config.py
import numpy as np

# Screen Settings
WIDTH, HEIGHT = 1280, 720

# Colors (BGR)
BLUE, GREEN, RED, YELLOW = (255, 0, 0), (0, 255, 0), (0, 0, 255), (0, 255, 255)
WHITE = (255, 255, 255)

# Brush Dynamics
BRUSH_MIN, BRUSH_MAX = 2, 30
PINCH_DIST_MIN, PINCH_DIST_MAX = 30, 200
BRUSH_SMOOTHING = 0.2

HEADER_HEIGHT = 100
# config.py
# ... (existing code)
ERASER_THICKNESS = 50

# config.py
# ... (existing code)
PALETTE_X, PALETTE_Y = 1050, 100
PALETTE_WIDTH, PALETTE_HEIGHT = 200, 400
DEFAULT_COLOR = (255, 0, 0) # Start with Blue

# config.py
# ... (existing settings)
# Add this:
CHANNELS = 4