import time
import keyboard
import pyautogui
time.sleep(2)
print("เริ่มทำงานแล้ว! โปรแกรมจะกด '8' ทุก ๆ 80 นาที (กด 'q' เพื่อหยุด)")

while True:
    if keyboard.is_pressed('q'):  # กด 'q' เพื่อหยุด
        print("หยุดแล้ว!")
        break

    keyboard.press('8')
    time.sleep(0.1)  # ปรับความเร็วการกด
    keyboard.release('8')
    time.sleep(8)

    keyboard.press('F3')
    time.sleep(0.1)  # ปรับความเร็วการกด
    keyboard.release('F3')
    time.sleep(3)

    pyautogui.moveTo(640, 454)  # ย้ายเมาส์ไปตำแหน่งเริ่มต้น  # กดปุ่มเมาส์ค้างไว้
    time.sleep(2)

    pyautogui.click(66, 342)  # คลิกที่ตำแหน่ง (66, 342)
    print("คลิกที่ตำแหน่ง (66, 342) แล้ว!")
    time.sleep(2)

    keyboard.press('f3')
    time.sleep(0.03)  # ปรับความเร็วการกด
    keyboard.release('f3')
    time.sleep(2)

    keyboard.press('enter')
    time.sleep(0.03)  # ปรับความเร็วการกด
    keyboard.release('enter')
    time.sleep(2)

    keyboard.press('1')
    time.sleep(0.03)  # ปรับความเร็วการกด
    keyboard.release('1')
    time.sleep(2)


    
    print("กดแล้ว! รอ 80 นาที...")
    time.sleep(4500)  # รอ 80 นาที (4800 วินาที)

