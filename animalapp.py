import time
import pyautogui
import keyboard
import tkinter as tk
from tkinter import messagebox

# ฟังก์ชันสำหรับคลิกเมาส์
def click_with_delay(position, delay=0.8, message=None):
    pyautogui.click(position)
    if message:
        print(message)
    time.sleep(delay)

# ฟังก์ชันที่รันโค้ดหลัก
def start_script():
    try:
        for round_num in range(8):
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
            time.sleep(300)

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
            time.sleep(300)

            # คลิกที่ตำแหน่งใหม่
            for _ in range(6):
                click_with_delay((976, 386), delay=1, message="Get pig")

            # กดปุ่ม Esc
            keyboard.press('esc')
            time.sleep(1)
            keyboard.release('esc')
            print(f"Finished loop {round_num + 1}")
        
        messagebox.showinfo("Finished", "Script completed successfully!")
    except Exception as e:
        messagebox.showerror("Error", f"An error occurred: {e}")

# สร้างหน้าต่าง GUI
root = tk.Tk()
root.title("Automated Clicker")
root.geometry("300x150")

# ปุ่มเริ่มทำงาน
start_button = tk.Button(root, text="Start Script", command=start_script, bg="green", fg="white")
start_button.pack(pady=20, ipadx=10, ipady=5)

# ปุ่มออก
exit_button = tk.Button(root, text="Exit", command=root.destroy, bg="red", fg="white")
exit_button.pack(pady=10, ipadx=10, ipady=5)

root.mainloop()
