import pyautogui
import time

# แสดงตำแหน่งของเมาส์ในขณะที่รอ
print("วางเมาส์ที่ตำแหน่งที่ต้องการแล้วรอ 5 วินาทีเพื่ออ่านตำแหน่ง")
time.sleep(4)

# แสดงตำแหน่งปัจจุบันของเมาส์
current_position = pyautogui.position()
print(f"ตำแหน่งปัจจุบันของเมาส์: {current_position}")

