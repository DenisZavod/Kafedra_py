import tkinter as tk
from tkinter import ttk
from ttkthemes import ThemedTk

def create_window_authorization():
   
    root = ThemedTk(theme="clam")
    root.geometry("700x370")
    root.title("Кафедра")
    root.resizable(False, False)
    root.configure(bg="#7FCCFF")


    style = ttk.Style()
    style.configure("Custom.TFrame", background="#7FFFD4") 

    style.configure("Custom1.TLabel", font=('Arial', 16, 'bold'), background="#7FFFD4")
    
    style.configure("Custom.TEntry")

   
    frame1 = ttk.Frame(root, style="Custom.TFrame")
    frame1.pack(expand=True, padx=10, pady=10) 


    frame_inbox = ttk.Frame(frame1, style="Custom.TFrame")
    frame_inbox.pack(padx=10, pady=10) 

    frame_inbox.grid_columnconfigure(1, weight=1, minsize=250)

    label_login = ttk.Label(frame_inbox, text='Логин:', style="Custom1.TLabel")
    label_login.grid(row=0, column=0, padx=5, pady=10, sticky="e") 

    login = ttk.Entry(frame_inbox, style="Custom.TEntry", font=('Arial', 16))
    login.grid(row=0, column=1, padx=5, pady=10, sticky="we") 

    label_password = ttk.Label(frame_inbox, text='Пароль:', style="Custom1.TLabel")
    label_password.grid(row=1, column=0, padx=5, pady=10, sticky="e") 

    password = ttk.Entry(frame_inbox, style="Custom.TEntry", show="*", font=('Arial', 16))
    password.grid(row=1, column=1, padx=5, pady=10, sticky="we") 

    root.mainloop()

create_window_authorization()