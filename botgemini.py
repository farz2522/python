import pyautogui
import time

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.1

time.sleep(1)


def run_one_round(image_x, image_y):
    pyautogui.click(x=-1141, y=902)
    time.sleep(1.5)

    pyautogui.click(x=-1141, y=902, button='right')
    time.sleep(1.5)

    pyautogui.click(x=-1036, y=626)
    time.sleep(1.8)

    pyautogui.moveTo(x=-1275, y=951,duration=0.2)
    pyautogui.click(x=-1275, y=951)
    time.sleep(1.8)

    pyautogui.moveTo(x=-1201, y=771,duration=0.2)
    pyautogui.click(x=-1201, y=771)
    time.sleep(1.8)

    # ตำแหน่งรูปที่เปลี่ยนตามรอบ
    pyautogui.moveTo(x=image_x, y=image_y,duration=0.5)
    time.sleep(0.8)

    pyautogui.click(x=image_x, y=image_y)
    time.sleep(1)

    pyautogui.click(x=-884, y=678)
    time.sleep(9)

    pyautogui.moveTo(x=-573, y=952,duration=0.1)
    time.sleep(0.1)
    pyautogui.click(x=-573, y=952)
    time.sleep(1.5)

    pyautogui.click(x=-399, y=562)
    time.sleep(1.5)

    for _ in range(38):
        pyautogui.scroll(-100)
        time.sleep(1)

    time.sleep(2)

    pyautogui.moveTo(x=-1034, y=526,duration=0.5)
    pyautogui.click(x=-1034, y=526)
    time.sleep(3)

    pyautogui.click(x=-57, y=156)
    time.sleep(7) 

    pyautogui.click(x=-887, y=678)
    time.sleep(2) #คำว่าsave 

    pyautogui.click(x=-1880, y=158)
    time.sleep(1.5)



#-----------------------------------
# กำหนดแถวทั้งหมด
#-----------------------------------

step = 111

rows = [
    {"y": 172, "start_x": -1686, "count": 9},  # แถว 1
    {"y": 334, "start_x": -1686, "count": 9},  # แถว 2
    {"y": 501, "start_x": -1687, "count": 9},  # แถว 3 (ใหม่)
    {"y": 615, "start_x": -1687, "count": 7},  # แถว 3 (ใหม่)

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
