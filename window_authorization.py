import tkinter as tk
from tkinter import ttk
from ttkthemes import ThemedTk
import pandas as pd
from tkinter import filedialog
from tkinter.messagebox import OK, INFO, showinfo 


# окно для авторизации в программе

def create_window_authorization():
    root = ThemedTk(theme="clam") #  Root window must be a ThemedTk window to apply themes.
    root.geometry("700x370")
    root.title("Кафедра")
    root.resizable(False, False)
    root.configure(bg="#7FCCFF")
    root.mainloop()

create_window_authorization()
