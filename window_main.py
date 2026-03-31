import tkinter as tk
from tkinter import ttk
from ttkthemes import ThemedTk

def create_window_main(root):
    window_main = tk.Toplevel(root)  
    window_main.title("АИС Кафедра")
    window_main.geometry("700x600")
    window_main.configure(bg="#7FCCFF")