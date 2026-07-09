import time
import pyautogui
import keyboard
import pyperclip

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.1

pyautogui.click(x=-886, y=673)
time.sleep(2)

pyautogui.click(x=-1538, y=59)
time.sleep(2)

pyautogui.click(x=-1690, y=173, button='right')
time.sleep(2)

pyautogui.click(x=-1556, y=698)
time.sleep(1) #rename

pyautogui.hotkey('ctrl', 'insert')
time.sleep(0.5)


time.sleep(1)
pyautogui.doubleClick(x=-1690, y=173)
time.sleep(2)

positions = [
    (-1686, 180),
    (-1585, 180),
    (-1484, 180),
]

count = 0

for x, y in positions:
    r, g, b = pyautogui.pixel(x, y)

    # ถ้าไม่ใช่พื้นหลังสีขาว = มีภาพ
    if not (r > 240 and g > 240 and b > 240):
        count += 1

print("จำนวนภาพ =", count)

pyautogui.click(-1686, 180)
time.sleep(3) #vide1

pyautogui.click(-900, 676)
time.sleep(5) #open

pyautogui.doubleClick(x=-1558, y=465)
time.sleep(2)

pyautogui.press('delete')

for _ in range(4):
    pyautogui.click(x=-1469, y=623)
    time.sleep(1)

time.sleep(3)
pyautogui.scroll(-1000)
time.sleep(2)

pyautogui.click(-1451, 248)
time.sleep(3) #add

pyautogui.click(-766, 649)
time.sleep(3) #next

pyautogui.click(-1353, 346)
time.sleep(1.5)

pyautogui.click(-1353, 346)
time.sleep(1.5)

pyautogui.hotkey("ctrl", "v")

# pyautogui.click(-1353, 346, button='right')
# time.sleep(1.5)

# pyautogui.click(-1250, 584)
# time.sleep(1)



pyautogui.click(-1170, 346)
time.sleep(3) 

pyautogui.click(-1470, 493)
time.sleep(2) 

pyautogui.click(-480, 925)
time.sleep(3) #next

pyautogui.click(-949, 579)
time.sleep(3)

pyautogui.hotkey('ctrl', 'a')
time.sleep(1)

pyautogui.press('delete')
time.sleep(1)

text = "กดซื้อ จิ้มตรงนี้"
pyperclip.copy(text)          # ใส่ข้อความลง clipboard
pyautogui.hotkey("ctrl", "v")  # กดวางอัตโนมัติ
time.sleep(1)

pyautogui.click(-770, 668)
time.sleep(3) #Add

pyautogui.click(-210, 282)
time.sleep(3) #sound

pyautogui.click(-1527, 378)
time.sleep(3) #song

pyautogui.click(-71, 154)
time.sleep(3) #save

pyautogui.click(-1503, 420)
time.sleep(3) #schedule

pyautogui.click(-1500, 458)
time.sleep(3) #

pyautogui.click(-1536, 345)
time.sleep(3) #เวลาชั่วโมงถัดไป

pyautogui.moveTo(-1449, 316)
time.sleep(2) #เวลาชั่วโมงถัดไป

time.sleep(1)
for _ in range(12):
    pyautogui.scroll(500)   # ค่าบวก = เลื่อนขึ้น
    time.sleep(0.1)

