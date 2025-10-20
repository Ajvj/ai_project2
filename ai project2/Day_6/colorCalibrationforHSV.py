import tkinter as tk
from PIL import Image, ImageTk
from tkinter import filedialog
import time, cv2
import numpy as np
import pyautogui
from threading import Thread

once = True
img_screenshot = None
cam = cv2.VideoCapture(0)

class App:
    original_image = None
    hsv_image = None
    taking_screenshot = False
    
    def __init__(self, master):
        self.img_path = None
        frame = tk.Frame(master)
        frame.grid()
        root.title("Sliders")
        
        self.hue_lbl = tk.Label(text="Hue", fg='red')
        self.hue_lbl.grid(row=2)

        self.low_hue = tk.Scale(master, label='Low', from_=0, to=179, length=500, orient=tk.HORIZONTAL, command=self.show_changes)
        self.low_hue.grid(row=3)

        self.high_hue = tk.Scale(master, label='High', from_=0, to=179, length=500, orient=tk.HORIZONTAL, command=self.show_changes)
        self.high_hue.set(179)
        self.high_hue.grid(row=4)

        self.sat_lbl = tk.Label(text="Saturation", fg='green')
        self.sat_lbl.grid(row=5)

        self.low_sat = tk.Scale(master, label='Low', from_=0, to=255, length=500, orient=tk.HORIZONTAL, command=self.show_changes)
        self.low_sat.set(100)
        self.low_sat.grid(row=6)

        self.high_sat = tk.Scale(master, label="High", from_=0, to=255, length=500, orient=tk.HORIZONTAL, command=self.show_changes)
        self.high_sat.set(255)
        self.high_sat.grid(row=7)

        self.val_lbl = tk.Label(text="Value", fg='Blue')
        self.val_lbl.grid(row=8)

        self.low_val = tk.Scale(master, label="Low", from_=0, to=255, length=500, orient=tk.HORIZONTAL, command=self.show_changes)
        self.low_val.set(100)
        self.low_val.grid(row=9)

        self.high_val = tk.Scale(master, label="High", from_=0, to=255, length=500, orient=tk.HORIZONTAL, command=self.show_changes)
        self.high_val.set(255)
        self.high_val.grid(row=10)

        self.print_btn = tk.Button(text='Print', command=self.print_values)
        self.print_btn.grid(row=2, column=1)

        self.reds = tk.Button(text="Reds", fg='red', command=self.preset_r)
        self.reds.grid(row=3, column=1)

        self.greens = tk.Button(text="Greens", fg='green', command=self.preset_g)
        self.greens.grid(row=4, column=1)

        self.blues = tk.Button(text="Blues", fg='blue', command=self.preset_b)
        self.blues.grid(row=5, column=1)

        self.open_btn = tk.Button(text="Open", command=self.open_file)
        self.open_btn.grid(row=6, column=1)

        self.screenshot_btn = tk.Button(text="Screenshot", command=self.screenshot_standby)
        self.screenshot_btn.grid(row=7, column=1)

        self.screenshot_timer_lbl = tk.Label(text="Timer", fg='Red')
        self.screenshot_timer_lbl.grid(row=8, column=1)

        self.hsv_img_lbl = tk.Label(text="HSV", image=None)
        self.hsv_img_lbl.grid(row=0, column=0)

        self.original_img_lbl = tk.Label(text='Original', image=None)
        self.original_img_lbl.grid(row=0, column=1)

    def open_file(self):
        global once
        once = True
        img_file = filedialog.askopenfilename()
        if img_file:
            self.img_path = img_file
            self.show_changes()
        else:
            print('No file selected')

    def preset_r(self):
        self.low_hue.set(0)
        self.high_hue.set(13)
        self.low_sat.set(100)
        self.high_sat.set(255)
        self.low_val.set(50)
        self.high_val.set(255)

    def preset_g(self):
        self.low_hue.set(36)
        self.high_hue.set(90)
        self.low_sat.set(100)
        self.high_sat.set(255)
        self.low_val.set(50)
        self.high_val.set(255)

    def preset_b(self):
        self.low_hue.set(80)
        self.high_hue.set(125)
        self.low_sat.set(100)
        self.high_sat.set(255)
        self.low_val.set(75)
        self.high_val.set(255)

    def show_changes(self, *args):
        if not self.img_path:
            return
        
        try:
            img = cv2.imread(self.img_path)
            img = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
        except Exception as e:
            print("Error loading image:", e)
            return

        low = np.array([self.low_hue.get(), self.low_sat.get(), self.low_val.get()])
        high = np.array([self.high_hue.get(), self.high_sat.get(), self.high_val.get()])
        mask = cv2.inRange(img, low, high)
        mask = Image.fromarray(mask)
        mask = ImageTk.PhotoImage(mask)
        self.hsv_img_lbl.configure(image=mask)
        self.hsv_img_lbl.image = mask

    def print_values(self):
        print("Low = [{},{},{}]".format(self.low_hue.get(), self.low_sat.get(), self.low_val.get()))
        print("High= [{},{},{}]".format(self.high_hue.get(), self.high_sat.get(), self.high_val.get()))

    def screenshot_standby(self):
        if not self.taking_screenshot:
            Thread(target=self.take_screenshot).start()

    def take_screenshot(self):
        global img_screenshot
        self.taking_screenshot = True
        time.sleep(2)
        screenshot = pyautogui.screenshot()
        img_screenshot = cv2.cvtColor(np.array(screenshot), cv2.COLOR_RGB2BGR)
        self.img_path = 'screenshot'
        self.show_changes()
        self.taking_screenshot = False

root = tk.Tk()
app = App(root)
root.mainloop()
