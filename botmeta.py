import pyautogui
import time

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.1

time.sleep(1)


def run_one_round(image_x, image_y):
    pyautogui.click(x=-1038, y=466)
    time.sleep(1.5)
    
    pyautogui.click(x=-1038, y=466, button='right')
    time.sleep(1.5)

    pyautogui.click(x=-988, y=667)
    time.sleep(1.8)

    pyautogui.moveTo(x=-1132, y=590,duration=0.2)
    pyautogui.click(x=-1132, y=590)
    time.sleep(1.8)

    pyautogui.moveTo(x=-1041, y=590,duration=0.2)
    pyautogui.click(x=-1041, y=492)
    time.sleep(1.8)

    # ตำแหน่งรูปที่เปลี่ยนตามรอบ
    pyautogui.moveTo(x=image_x, y=image_y,duration=0.5)
    time.sleep(0.8)

    pyautogui.click(x=image_x, y=image_y)
    time.sleep(1)

    pyautogui.click(x=-884, y=678)
    time.sleep(11)

    pyautogui.moveTo(x=-545, y=722,duration=0.1)
    time.sleep(0.1)
    pyautogui.click(x=-545, y=722)
    time.sleep(1.5)

    for _ in range(10):
        pyautogui.scroll(-100)
        time.sleep(0.5)

    time.sleep(28)

    pyautogui.click(x=-633, y=730)
    time.sleep(8)

    pyautogui.click(x=-175, y=185)
    time.sleep(3)

    pyautogui.click(x=-887, y=678)
    time.sleep(3) #คำว่าsave 

    pyautogui.click(x=-212, y=965)
    time.sleep(1.5)


    pyautogui.write("Gently touch the shirt with your hand from the outside.", interval=0.05)

    pyautogui.click(x=-704, y=879)
    time.sleep(1.5) #animation

    
    pyautogui.click(x=-49, y=152)
    time.sleep(1.5) #กากบาท

    pyautogui.click(x=-1860, y=230)
    time.sleep(5) #ไปดูวิด๊โอ

    pyautogui.click(x=-1860, y=230)
    time.sleep(20) #ไปดูวิด๊โอ

    pyautogui.click(x=-175, y=185)
    time.sleep(4)

    pyautogui.click(x=-887, y=678)
    time.sleep(1.5) #คำว่าsave 

    pyautogui.click(x=-1882, y=161)
    time.sleep(1.5)

    pyautogui.click(x=-1807, y=210)
    time.sleep(1.5)

    pyautogui.click(x=-1829, y=60)
    time.sleep(7)



#-----------------------------------
# กำหนดแถวทั้งหมด
#-----------------------------------

step = 111

rows = [
    {"y": 172, "start_x": -1686, "count": 9},  # แถว 1
    {"y": 334, "start_x": -1686, "count": 9},  # แถว 2
    {"y": 501, "start_x": -1687, "count": 9},  # แถว 3 (ใหม่)
    {"y": 615, "start_x": -1687, "count": 9},  # แถว 3 (ใหม่)
]

#-----------------------------------
# Loop แถว + รูป
#-----------------------------------
for r_idx, row in enumerate(rows):
    print(f"\n▶ เริ่มแถว {r_idx+1} (y = {row['y']})")

    for i in range(row["count"]):
        current_x = row["start_x"] + (i * step)

        print(f"   รูป {i+1} → click x={current_x}, y={row['y']}")
        run_one_round(current_x, row["y"])
