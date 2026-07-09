import cv2
import numpy as np
import mss
import pyautogui
import keyboard
import time

# โหลด template รูปปุ่ม (A, S, D, W)
templates = {
    "a": cv2.imread("A.png", 0),
    "s": cv2.imread("S.png", 0),
    "d": cv2.imread("D.png", 0),
    "w": cv2.imread("W.png", 0),
}

# ตั้งค่า ROI
screen_width, screen_height = pyautogui.size()
roi_width, roi_height = 500, 300
offset_x, offset_y = 0, 400

roi_x = (screen_width - roi_width) // 2 + offset_x
roi_y = screen_height - offset_y

# กำหนดคีย์ที่อนุญาต
allowed_keys = {"a", "s", "d", "w"}

# ฟังก์ชันกรองตำแหน่งซ้ำ
def is_far_enough(new_x, new_y, existing, min_dist=30):
    for (x, y) in existing:
        if abs(new_x - x) < min_dist and abs(new_y - y) < min_dist:
            return False
    return True

with mss.mss() as sct:
    monitor = {"top": roi_y, "left": roi_x, "width": roi_width, "height": roi_height}

    while True:
        screenshot = sct.grab(monitor)
        img = np.array(screenshot)
        img_gray = cv2.cvtColor(img, cv2.COLOR_BGRA2GRAY)

        detected_keys = []

        for key, template in templates.items():
            if template is None:
                print(f"Template for '{key}' not loaded properly.")
                continue

            res = cv2.matchTemplate(img_gray, template, cv2.TM_CCOEFF_NORMED)
            loc = np.where(res >= 0.8)

            filtered_pts = []
            for pt in zip(*loc[::-1]):
                x, y = pt
                if is_far_enough(x, y, filtered_pts):
                    filtered_pts.append((x, y))
                    detected_keys.append((x, key, pt, template))

        # เรียงจากซ้ายไปขวา แล้วเอาแค่ 5 ตัว
        detected_keys.sort()
        detected_keys = detected_keys[:5]

        for x, key, pt, template in detected_keys:
            print(f"Detected {key.upper()} at x={x} - Pressing key")

            if key in allowed_keys:

                keyboard.press(key)
                time.sleep(0.05)
                keyboard.release(key)


            time.sleep(0.2)

            # วาดกรอบ
            cv2.rectangle(img, pt, (pt[0] + template.shape[1], pt[1] + template.shape[0]), (0, 255, 0), 2)
            cv2.putText(img, key.upper(), (pt[0], pt[1] - 10), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

        # วาดกรอบ ROI
        cv2.rectangle(img, (0, 0), (roi_width - 1, roi_height - 1), (0, 0, 255), 2)
        # cv2.imshow("ROI", img)

        print("Waiting...\n")
        time.sleep(2.0)

        if cv2.waitKey(1) & 0xFF == 27:
            break

cv2.destroyAllWindows()
