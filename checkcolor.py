import pyautogui
import numpy as np
import cv2
from pynput.mouse import Listener

def get_color_at_position(x, y):
    # จับภาพหน้าจอบริเวณที่ตำแหน่งเมาส์อยู่
    screenshot = pyautogui.screenshot(region=(x, y, 1, 1))  # จับภาพขนาด 1x1 ที่ตำแหน่ง (x, y)
    color = np.array(screenshot)  # แปลงภาพเป็น NumPy array
    bgr_color = color[0, 0, ::-1]  # ดึงค่าสี BGR (OpenCV ใช้ BGR)
    return bgr_color

def on_click(x, y, button, pressed):
    if pressed:  # เช็คว่าเมาส์ถูกกด
        bgr_color = get_color_at_position(x, y)
        hsv_color = cv2.cvtColor(np.uint8([[bgr_color]]), cv2.COLOR_BGR2HSV)[0][0]  # แปลงเป็น HSV
        print(f"ตำแหน่ง ({x}, {y}) - BGR: {bgr_color}, HSV: {hsv_color}")

# ใช้ pynput เพื่อฟังการคลิกเมาส์
print("คลิกที่ตำแหน่งที่ต้องการตรวจสอบสี (กด ESC เพื่อออก)")
with Listener(on_click=on_click) as listener:
    listener.join()
