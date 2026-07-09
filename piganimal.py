import time
import pyautogui  # ใช้ pyautogui สำหรับการคลิกเมาส์
import keyboard  # ใช้ keyboard ไลบรารีสำหรับกดปุ่ม

# รอเวลา 3 วินาที เพื่อเตรียมพร้อม
time.sleep(1)

# ฟังก์ชันสำหรับคลิกเมาส์
def click_with_delay(position, delay=0.8, message=None):
    pyautogui.click(position)
    if message:
        print(message)
    time.sleep(delay)

# ลูปทั้งหมด 26 รอบ
for round_num in range(26):
    print(f"Starting loop {round_num + 1}")
    time.sleep(3)
    # กดปุ่ม 'e' ค้างไว้ 1 วินาที
    keyboard.press('e')
    time.sleep(1)
    keyboard.release('e')
    time.sleep(1)
    # คลิกเมาส์ในตำแหน่ง
    for _ in range(6):
        click_with_delay((1219, 778), delay=1.5, message="Clicked")

    # รอ 5 นาที
    print("Waiting for 5 minutes...")
    for i in range(310, 0, -10):  # ลดเวลาทีละ 10 วินาที
        print(f"Waiting... {i} seconds remaining")
        time.sleep(10)

    # คลิกตำแหน่งต่าง ๆ
    positions = [
        (976, 386), (848, 361), (985, 478), (849, 458),
        (986, 576), (856, 557), (991, 671), (847, 654),
        (989, 770), (851, 752)
    ]
    for pos in positions:
        click_with_delay(pos, message=f"Clicked at {pos}")

    # รออีก 5 นาที
    print("Waiting for another 5 minutes...")
    for i in range(310, 0, -10):  # ลดเวลาทีละ 10 วินาที
        print(f"Waiting... {i} seconds remaining")
        time.sleep(10)

    # คลิกที่ตำแหน่งใหม่
    for _ in range(6):
        click_with_delay((976, 386), delay=1, message="Get pig")

    # กดปุ่ม Esc
    keyboard.press('esc')
    time.sleep(1)
    keyboard.release('esc')
    time.sleep(3)

    # ตรวจสอบทุกๆ 7 รอบให้กด Shift + 8
    if (round_num + 1) % 7 == 0:
        print("Pressing Shift + 8 after every 7 rounds...")
        keyboard.press('shift')  # กด Shift ค้างไว้
        keyboard.press('8')      # กดปุ่ม 8 ค้างไว้
        time.sleep(1)            # ค้างไว้ 1 วินาที (จำลองการกดค้าง)
        keyboard.release('8')    # ปล่อยปุ่ม 8
        keyboard.release('shift')# ปล่อยปุ่ม Shift
        time.sleep(5)

    print(f"Finished loop {round_num + 1}")


