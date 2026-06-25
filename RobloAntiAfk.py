import pygetwindow as gw
import win32api
import win32gui
import win32con
import time

import keyboard
import os


def emergency_stop():
    print("Emergency Stop activated")
    os._exit(0)

keyboard.add_hotkey("F8", lambda: emergency_stop)




def click_window(hwnd, x, y):
    lp = win32api.MAKELONG(x, y)
    win32gui.PostMessage(hwnd, win32con.WM_LBUTTONDOWN, win32con.MK_LBUTTON, lp)
    win32gui.PostMessage(hwnd, win32con.WM_LBUTTONUP, 0, lp)


while True:
    windows = gw.getWindowsWithTitle("Roblox")
    print("Sleeping...")
    time.sleep(18 * 60)

    if windows:
        print("Found:", windows[0].title)
        win = windows[0]
        win.restore()   # restores if minimized
        win.activate()  # brings to front
        hwnd = win32gui.FindWindow(None, "Roblox")
        click_window(hwnd, 0, 0)
        win.minimize()
        print("Click sent")
    else:
        print("not found")


