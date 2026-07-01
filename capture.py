import win32gui

import cv2
import mss
import numpy as np
import win32gui


class ScreenCapture:

    def __init__(self, title="LDPlayer"):

        self.sct = mss.mss()

        self.title = title

        self.monitor = None

        self.update_window()

    def update_window(self):

        hwnd = win32gui.FindWindow(None, self.title)

        if hwnd == 0:
            raise Exception("หา LDPlayer ไม่เจอ")

        left, top, right, bottom = win32gui.GetWindowRect(hwnd)

        self.monitor = {
            "left": left,
            "top": top,
            "width": right - left,
            "height": bottom - top
        }

    def grab(self):

        img = self.sct.grab(self.monitor)

        frame = np.array(img)

        frame = cv2.cvtColor(frame, cv2.COLOR_BGRA2BGR)

        return frame
    
def find_window():
    targets = []

    def callback(hwnd, extra):
        if win32gui.IsWindowVisible(hwnd):
            title = win32gui.GetWindowText(hwnd)
            if title:
                targets.append((hwnd, title))

    win32gui.EnumWindows(callback, None)

    for hwnd, title in targets:
        if "LDPlayer" in title or "_cc" in title:
            return hwnd

    raise Exception("ไม่พบหน้าต่าง LDPlayer")