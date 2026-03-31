import tkinter as tk
from tkinter import ttk
from ttkthemes import ThemedTk
import logik_authorization as la


def button1_clicked(login, password, root):
    print("Кнопка 1 была нажата!")
    la.auth_user(login, password, root)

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

    style.configure(
        "CustomButton.TButton",
        background="#FF8C00",
        foreground="white",
        relief="raised",
        borderwidth=1
    )

    style.map(
    "CustomButton.TButton",
    background=[("active", "#B22222")],  # Новый цвет при наведении
    )

   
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

    button1 = ttk.Button(frame_inbox, text="Войти", style="CustomButton.TButton", command=lambda:button1_clicked(login, password, root))
    button1.grid(row=2, column=1, padx=5, pady=10, sticky="we", rowspan=2)


    root.mainloop()

create_window_authorization()


