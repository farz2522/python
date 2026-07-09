import time
import pyautogui
import keyboard

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.1

# จุดเริ่ม
start_points = [
    (430, 956),
    (881, 953),
]

# จุดปลาย
end_points = [
    (230, 217), (365, 217), (500, 217), (635, 217), (770, 217),
    (905, 217), (1040, 217), (1175, 217), (1310, 217), (1445, 217),

    (230, 329), (365, 329), (500, 329), (635, 329), (770, 329),
    (905, 329), (1040, 329), (1175, 329), (1310, 329), (1445, 329),

    (230, 439), (365, 439), (500, 439), (635, 439), (770, 439),
    (905, 439), (1040, 439), (1175, 439), (1310, 439), (1445, 439),

    (230, 553), (365, 553), (500, 553), (635, 553), (770, 553),
    (905, 553), (1040, 553), (1175, 553), (1310, 553), (1445, 553),

    (230, 665), (365, 665), (500, 665), (635, 665), (770, 665),
    (905, 665), (1040, 665), (1175, 665), (1310, 665), (1445, 665),

    (230, 778), (365, 778), (500, 778), (635, 778), (770, 778),
    (905, 778), (1040, 778), (1175, 778), (1310, 778), (1445, 778),
]

next_points = [
    (1766, 17),
    (1183, 532),
    (1158, 690),
    (1184, 821)
]

final_x, final_y = 1265, 802

print("เริ่มทำงานใน 3 วินาที... (กด Q เพื่อยกเลิก)")
time.sleep(3)

# จำนวนรอบ = ใช้ end_points ทีละ 2 จุดต่อรอบ
total_rounds = len(end_points) // len(start_points)

for round_index in range(total_rounds):

    if keyboard.is_pressed("q"):
        print("\n‼ ยกเลิกการทำงานแล้ว")
        break

    print(f"\n===== เริ่มรอบที่ {round_index + 1} =====")

    base_index = round_index * len(start_points)

    # ------ ส่วนที่ 1 ------
    for i, (start_x, start_y) in enumerate(start_points):

        end_index = base_index + i
        if end_index >= len(end_points):
            break

        end_x, end_y = end_points[end_index]

        pyautogui.moveTo(start_x, start_y, duration=0.3)
        pyautogui.click()

        pyautogui.moveTo(end_x, end_y, duration=0.6)
        pyautogui.click()

        # ลากเฉพาะจุดแรกของแต่ละรอบ
        if i == 0:
            time.sleep(1.5)
            pyautogui.moveTo(1066, 656)
            pyautogui.mouseDown()
            pyautogui.moveTo(850, 658, duration=0.5)
            pyautogui.mouseUp()
            time.sleep(0.5)

        time.sleep(3)
        pyautogui.press("enter")
        time.sleep(1)

    print("ครบจุดหลักแล้ว — ไปส่วนที่ 2")
    time.sleep(150)

    # ------ ส่วนที่ 2 ------
    for nx, ny in next_points:
        if keyboard.is_pressed("q"):
            raise SystemExit
        pyautogui.moveTo(nx, ny, duration=0.4)
        pyautogui.click()
        time.sleep(1)

    time.sleep(15)

    # ------ จุดสุดท้าย ------
    pyautogui.moveTo(final_x, final_y, duration=0.5)
    pyautogui.click()

    print(f"✔ รอบที่ {round_index + 1} เสร็จ")

print("🎉 งานจบแล้ว")
