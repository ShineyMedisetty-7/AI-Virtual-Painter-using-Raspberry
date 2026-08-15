import cv2
import numpy as np
import config
import datetime
import os

class Canvas:
    def __init__(self):
        self.img_canvas = np.zeros((config.HEIGHT, config.WIDTH, 3), np.uint8)
        self.brush_thickness = config.BRUSH_MIN
        self.is_eraser = False
        self.current_color = config.DEFAULT_COLOR
        self.palette = self._create_palette()

    def _create_palette(self):
        palette = np.zeros((config.PALETTE_HEIGHT, config.PALETTE_WIDTH, 3), np.uint8)
        for y in range(config.PALETTE_HEIGHT):
            hue = int((y / config.PALETTE_HEIGHT) * 180)
            color = cv2.cvtColor(
                np.uint8([[[hue, 255, 255]]]),
                cv2.COLOR_HSV2BGR
            )[0][0]
            palette[y, :] = color
        return palette

    def draw_palette(self, frame):
        frame[
            config.PALETTE_Y:config.PALETTE_Y + config.PALETTE_HEIGHT,
            config.PALETTE_X:config.PALETTE_X + config.PALETTE_WIDTH,
        ] = self.palette
        return frame

    def select_color(self, y_pos):
        if 0 <= y_pos < config.PALETTE_HEIGHT:
            hue = int((y_pos / config.PALETTE_HEIGHT) * 180)
            color = cv2.cvtColor(
                np.uint8([[[hue, 255, 255]]]),
                cv2.COLOR_HSV2BGR
            )[0][0]
            self.current_color = tuple(map(int, color))

    def update_thickness(self, dist):
        target = (
            config.ERASER_THICKNESS
            if self.is_eraser
            else np.interp(
                dist,
                [config.PINCH_DIST_MIN, config.PINCH_DIST_MAX],
                [config.BRUSH_MIN, config.BRUSH_MAX],
            )
        )
        self.brush_thickness = int(
            config.BRUSH_SMOOTHING * target
            + (1 - config.BRUSH_SMOOTHING) * self.brush_thickness
        )

    def draw(self, frame, xp, yp, x1, y1):
        color = (0, 0, 0) if self.is_eraser else self.current_color
        cv2.line(
            self.img_canvas,
            (xp, yp),
            (x1, y1),
            color,
            self.brush_thickness,
        )
        return frame

    def get_output(self, frame):
        gray = cv2.cvtColor(self.img_canvas, cv2.COLOR_BGR2GRAY)
        _, mask = cv2.threshold(gray, 50, 255, cv2.THRESH_BINARY_INV)
        mask = cv2.cvtColor(mask, cv2.COLOR_GRAY2BGR)

        background = cv2.bitwise_and(frame, mask)
        return cv2.bitwise_or(background, self.img_canvas)

    def recognize_shape(self, points):
        pts = np.array(points, dtype=np.int32)
        peri = cv2.arcLength(pts, True)
        approx = cv2.approxPolyDP(pts, 0.04 * peri, True)

        if len(approx) == 3:
            return "Triangle", approx
        if len(approx) == 4:
            return "Rectangle", approx

        area = cv2.contourArea(pts)
        circularity = 4 * np.pi * (area / (peri * peri + 1e-5))

        if circularity > 0.8:
            return "Circle", approx

        return None, None

    def clear(self):
        self.img_canvas = np.zeros((config.HEIGHT, config.WIDTH, 3), np.uint8)

    def save(self):
        os.makedirs("exports", exist_ok=True)
        filename = f"exports/paint_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        cv2.imwrite(filename, self.img_canvas)
        return filename

