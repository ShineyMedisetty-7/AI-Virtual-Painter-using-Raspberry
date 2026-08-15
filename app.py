import cv2
import math
import hand_tracking as ht
import canvas as cvs
import config

# -----------------------------
# Optional Voice Controller
# -----------------------------
try:
    from voice import VoiceController
    voice = VoiceController()
    voice.start()
except Exception:
    voice = None

# -----------------------------
# Camera Initialization
# -----------------------------
cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, config.WIDTH)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, config.HEIGHT)

# -----------------------------
# Initialize Components
# -----------------------------
detector = ht.HandDetector(detection_con=0.85)
painter = cvs.Canvas()

xp, yp = 0, 0
stroke_buffer = []

# -----------------------------
# Main Loop
# -----------------------------
while True:

    success, img = cap.read()

    if not success:
        break

    img = cv2.flip(img, 1)

    # Detect Hands
    img, hands_data = detector.find_hands(img)

    # Draw HSV Palette
    img = painter.draw_palette(img)

    # -----------------------------
    # Process Hands
    # -----------------------------
    for hand in hands_data:

        lm = hand["lm_list"]

        x1 = lm[8][1]
        y1 = lm[8][2]

        # -----------------------------
        # Color Palette
        # -----------------------------
        if (
            config.PALETTE_X < x1 < config.PALETTE_X + config.PALETTE_WIDTH
            and
            config.PALETTE_Y < y1 < config.PALETTE_Y + config.PALETTE_HEIGHT
        ):

            painter.select_color(y1 - config.PALETTE_Y)

            xp, yp = 0, 0
            stroke_buffer.clear()

            continue

        # -----------------------------
        # Drawing
        # -----------------------------
        if hand["type"] == "Right":

            dist = math.hypot(
                lm[4][1] - lm[8][1],
                lm[4][2] - lm[8][2]
            )

            painter.update_thickness(dist)

            index_up = lm[8][2] < lm[6][2]

            if index_up:

                if xp == 0 and yp == 0:
                    xp, yp = x1, y1

                img = painter.draw(
                    img,
                    xp,
                    yp,
                    x1,
                    y1
                )

                stroke_buffer.append((x1, y1))

                xp, yp = x1, y1

            else:

                if len(stroke_buffer) > 20:

                    try:
                        shape = painter.recognize_shape(
                            stroke_buffer
                        )

                        if shape:
                            print("Detected:", shape)

                    except Exception as e:
                        print(e)

                stroke_buffer.clear()

                xp, yp = 0, 0


    # -----------------------------
    # Voice Commands
    # -----------------------------
    if voice is not None:

        command = voice.get_command()

        if command:

            print("Voice Command:", command)

            if "blue" in command:
                painter.current_color = (255, 0, 0)

            elif "green" in command:
                painter.current_color = (0, 255, 0)

            elif "red" in command:
                painter.current_color = (0, 0, 255)

            elif "yellow" in command:
                painter.current_color = (0, 255, 255)

            elif "eraser" in command:
                painter.is_eraser = True

            elif "draw" in command:
                painter.is_eraser = False

            elif "clear" in command:
                painter.clear()
                stroke_buffer.clear()
                xp, yp = 0, 0

            elif "save" in command:
                filename = painter.save()
                print(f"Saved: {filename}")

    # -----------------------------
    # Merge Drawing + Camera
    # -----------------------------
    img = painter.get_output(img)

    # -----------------------------
    # UI
    # -----------------------------
    cv2.putText(
        img,
        f"Brush: {painter.brush_thickness}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255, 255, 255),
        2,
    )

    mode = "ERASER" if painter.is_eraser else "DRAW"
    mode_color = (0, 0, 255) if painter.is_eraser else (0, 255, 0)

    cv2.putText(
        img,
        f"Mode: {mode}",
        (20, 80),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        mode_color,
        2,
    )

    cv2.rectangle(
        img,
        (20, 100),
        (70, 150),
        painter.current_color,
        -1,
    )

    cv2.putText(
        img,
        "Color",
        (80, 135),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (255, 255, 255),
        2,
    )

    # -----------------------------
    # Show Window
    # -----------------------------
    cv2.imshow("AI Virtual Painter Pro", img)

    # -----------------------------
    # Keyboard Controls
    # -----------------------------
    key = cv2.waitKey(1) & 0xFF

    if key == ord("q"):
        break

    elif key == ord("c"):
        painter.clear()
        stroke_buffer.clear()
        xp, yp = 0, 0

    elif key == ord("s"):
        filename = painter.save()
        print(f"Saved: {filename}")

    elif key == ord("e"):
        painter.is_eraser = not painter.is_eraser
        print(
            "Eraser:",
            "ON" if painter.is_eraser else "OFF"
        )

# -----------------------------
# Cleanup
# -----------------------------
cap.release()
cv2.destroyAllWindows()