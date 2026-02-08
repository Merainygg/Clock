#!/usr/bin/env python
# -*- encoding: utf-8 -*-
'''
@author: guojunchao
@contact: guojunchao@memsensing.com
@file: DeskClock.py
@time: 2023/6/28 12:31
'''

import datetime
import random
import tkinter as tk
import json
import os

try:
    import pywintypes
except ImportError:
    pass

import win32api
import win32con
import win32gui

CONFIG_FILE = "window_config.json"


def update_time():
    current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    time_label.config(text=current_time)
    if random_color_enabled:
        update_font_color()
    root.after(1000, update_time)  # 每隔1秒更新时间

def set_window_topmost():
    root.attributes("-topmost", True)  # 将窗口置顶

def show_window_menu(event):
    window_menu.post(event.x_root, event.y_root)  # 在鼠标右键位置显示窗口菜单

def minimize_window():
    root.iconify()  # 最小化窗口

def maximize_window():
    root.attributes('-zoomed', True)  # 最大化窗口

def close_window():
    save_config()  # 保存窗口位置
    root.destroy()  # 关闭窗口

def start_drag(event):
    global last_x, last_y
    last_x = event.x
    last_y = event.y

def drag_window(event):
    x = root.winfo_x() + (event.x - last_x)
    y = root.winfo_y() + (event.y - last_y)
    root.geometry(f"+{x}+{y}")

def update_font_color():
    current_color = next(color_generator)  # 从生成器获取下一个颜色
    time_label.config(fg=current_color)  # 设置字体颜色

def generate_colors():
    while True:
        color = "#%06x" % random.randint(0, 0xFFFFFF)  # 生成随机颜色
        yield color

def toggle_random_color():
    global random_color_enabled
    random_color_enabled = not random_color_enabled
    if random_color_enabled:
        update_font_color()  # 打开随机颜色，更新字体颜色
    else:
        time_label.config(fg='white')  # 关闭随机颜色，设置字体颜色为白色


def set_window_transparent(hwnd):
    # 设置窗口为透明
    win32gui.SetWindowLong(hwnd, win32con.GWL_EXSTYLE, win32gui.GetWindowLong(hwnd, win32con.GWL_EXSTYLE) | win32con.WS_EX_LAYERED)
    win32gui.SetLayeredWindowAttributes(hwnd, win32api.RGB(0, 0, 0), 0, win32con.LWA_COLORKEY)


def load_config():
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, 'r') as f:
                config = json.load(f)
                return config.get('x'), config.get('y')
        except Exception as e:
            print(f"Error loading config: {e}")
    return None, None

def save_config():
    try:
        x = root.winfo_x()
        y = root.winfo_y()
        config = {'x': x, 'y': y}
        with open(CONFIG_FILE, 'w') as f:
            json.dump(config, f)
    except Exception as e:
        print(f"Error saving config: {e}")


root = tk.Tk()
root.title("时间日期应用程序")
root.configure(bg="black")

color_generator = generate_colors()
root.overrideredirect(True)  # 去除窗口标题栏

# 加载并应用保存的窗口位置
start_x, start_y = load_config()
if start_x is not None and start_y is not None:
    root.geometry(f"+{start_x}+{start_y}")

random_color_enabled = True  # 默认启用随机颜色

time_label = tk.Label(root, font=("Aptos", 24, 'bold'), bg="black")
time_label.pack(pady=20)

update_time()  # 更新时间

root.bind("<Button-3>", show_window_menu)  # 绑定鼠标右键点击事件

window_menu = tk.Menu(root, tearoff=0)
window_menu.add_command(label="最小化", command=minimize_window)
window_menu.add_command(label="最大化", command=maximize_window)
window_menu.add_command(label="随机颜色", command=toggle_random_color)
window_menu.add_separator()
window_menu.add_command(label="关闭", command=close_window)

root.bind("<ButtonPress-1>", start_drag)  # 绑定鼠标左键按下事件
root.bind("<B1-Motion>", drag_window)  # 绑定鼠标拖动事件

hwnd = root.winfo_id()  # 获取窗口句柄
set_window_transparent(hwnd)  # 设置窗口为透明

set_window_topmost()
root.mainloop()

