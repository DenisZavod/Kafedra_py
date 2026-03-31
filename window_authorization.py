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

    #Стили для интерфейса фрейма
    style = ttk.Style()
    style.configure(
        "Custom.TFrame",
        background="#7FFFD4"
    )

    #создаем контейнер для полей ввода и кнопок
    frame1 = ttk.Frame(root, style="Custom.TFrame")
    frame1.pack(padx=10, pady=10, expand=True, fill=tk.BOTH)


    #Стили для полей ввода
    style_enter = ttk.Style()
    style_enter.configure(
        "Custom.TEntry"
    )

    style_label = ttk.Style()
    style_label.configure(
        "Custom1.TLabel",
        background = "#8F59CC",
    )


    label_login = ttk.Label(frame1, text='Введите логин', style ="Custom1.TLabel", font='Arial, 16')
    label_login.grid(row=0, column=0, padx=10, pady=10)


    login = ttk.Entry(frame1, style="Custom.TEntry", font=("Arial", 16))
    login.grid(row=0, column=1, padx=10, pady=10, columnspan=5)

    label_password = ttk.Label(frame1, text='Введите логин', style ="Custom1.TLabel", font='Arial, 16')
    label_password.grid(row=1, column=0, padx=10, pady=10)

    password = ttk.Entry(frame1, style="Custom.TEntry", font=("Arial", 16))
    password.grid(row=1, column=1, padx=10, pady=10, columnspan=5)
    root.mainloop()
    

create_window_authorization()
