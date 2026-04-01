import tkinter as tk
from tkinter import ttk
from ttkthemes import ThemedTk
from tkinter import filedialog
from tkinter.messagebox import OK, INFO, showinfo
import user_settings as ust


def btn_1cliked(login, password):
    ust.update_save_settings(login, password)

def create_window_user_settings(root):
    window_user_settings = tk.Toplevel(root)  
    window_user_settings.title("Настройки профиля пользователя")
    window_user_settings.geometry("700x450")
    window_user_settings.resizable(False, False)
    window_user_settings.configure(bg="#7FCCFF")


    style4 = ttk.Style()
    style4.configure("Custom4.TFrame", background="#7FFFD4") 

    style4.configure("Custom4.TLabel", font=('Arial', 16, 'bold'), background="#7FFFD4")
    
    style4.configure("Custom4.TEntry")

    style4.configure(
        "CustomButton4.TButton",
        background="#FF8C00",
        foreground="white",
        relief="raised",
        borderwidth=1
    )

    style4.map(
    "CustomButton4.TButton",
    background=[("active", "#B22222")],  # Новый цвет при наведении
    )

    frame_user_setting = ttk.Frame(window_user_settings, style="Custom4.TFrame")
    frame_user_setting.pack(expand=True, padx=10, pady=10) 


    frame_inbox3 = ttk.Frame(frame_user_setting, style="Custom4.TFrame")
    frame_inbox3.pack(padx=10, pady=10) 

    frame_inbox3.grid_columnconfigure(1, weight=1, minsize=250)

    llogin = ttk.Label(frame_inbox3, text='login:', style="Custom4.TLabel")
    llogin.grid(row=0, column=0, padx=5, pady=10, sticky="e") 

    login = ttk.Entry(frame_inbox3, style="Custom4.TEntry", font=('Arial', 16))
    login.grid(row=0, column=1, padx=5, pady=10, sticky="we") 


    lpassword = ttk.Label(frame_inbox3, text='password:', style="Custom4.TLabel")
    lpassword.grid(row=1, column=0, padx=5, pady=10, sticky="e")  

    password = ttk.Entry(frame_inbox3, style="Custom4.TEntry", font=('Arial', 16))
    password.grid(row=1, column=1, padx=5, pady=10, sticky="we") 


    button1 = ttk.Button(frame_inbox3, text="Изменить данные", style="CustomButton4.TButton", command=lambda:btn_1cliked(login,password))
    button1.grid(row=2, column=1, padx=5, pady=10, sticky="we", rowspan=2)

    ust.user_data(login)