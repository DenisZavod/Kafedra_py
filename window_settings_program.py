import tkinter as tk
from tkinter import ttk
from ttkthemes import ThemedTk
from tkinter import filedialog
from tkinter.messagebox import OK, INFO, showinfo
import logik_settings_program as lsp


def button1_clicked(host, port, user, password, db):
    lsp.update_save_settings(host, port, user, password, db)
    showinfo(title="Уведомление АИС", message="Изменения сохранены!")


def create_window_settings_program(root):
    
    window_settings = tk.Toplevel(root)  
    window_settings.title("Настройки удаленного доступа")
    window_settings.geometry("700x450")
    window_settings.resizable(False, False)
    window_settings.configure(bg="#7FCCFF")

    style3 = ttk.Style()
    style3.configure("Custom3.TFrame", background="#7FFFD4") 

    style3.configure("Custom3.TLabel", font=('Arial', 16, 'bold'), background="#7FFFD4")
    
    style3.configure("Custom3.TEntry")

    style3.configure(
        "CustomButton3.TButton",
        background="#FF8C00",
        foreground="white",
        relief="raised",
        borderwidth=1
    )

    style3.map(
    "CustomButton3.TButton",
    background=[("active", "#B22222")],  # Новый цвет при наведении
    )

    frame_setting = ttk.Frame(window_settings, style="Custom3.TFrame")
    frame_setting.pack(expand=True, padx=10, pady=10) 


    frame_inbox2 = ttk.Frame(frame_setting, style="Custom3.TFrame")
    frame_inbox2.pack(padx=10, pady=10) 

    frame_inbox2.grid_columnconfigure(1, weight=1, minsize=250)

    lhost = ttk.Label(frame_inbox2, text='host:', style="Custom1.TLabel")
    lhost.grid(row=0, column=0, padx=5, pady=10, sticky="e") 

    host = ttk.Entry(frame_inbox2, style="Custom.TEntry", font=('Arial', 16))
    host.grid(row=0, column=1, padx=5, pady=10, sticky="we") 

    lport = ttk.Label(frame_inbox2, text='port:', style="Custom1.TLabel")
    lport.grid(row=1, column=0, padx=5, pady=10, sticky="e") 

    port = ttk.Entry(frame_inbox2, style="Custom.TEntry", font=('Arial', 16))
    port.grid(row=1, column=1, padx=5, pady=10, sticky="we") 

    luser = ttk.Label(frame_inbox2, text='user:', style="Custom1.TLabel")
    luser.grid(row=2, column=0, padx=5, pady=10, sticky="e")  

    user = ttk.Entry(frame_inbox2, style="Custom.TEntry", font=('Arial', 16))
    user.grid(row=2, column=1, padx=5, pady=10, sticky="we")

    lpassword = ttk.Label(frame_inbox2, text='password:', style="Custom1.TLabel")
    lpassword.grid(row=3, column=0, padx=5, pady=10, sticky="e")  

    password = ttk.Entry(frame_inbox2, style="Custom.TEntry", font=('Arial', 16))
    password.grid(row=3, column=1, padx=5, pady=10, sticky="we") 

    ldb = ttk.Label(frame_inbox2, text='database:', style="Custom1.TLabel")
    ldb.grid(row=4, column=0, padx=5, pady=10, sticky="e")  

    db = ttk.Entry(frame_inbox2, style="Custom.TEntry", font=('Arial', 16))
    db.grid(row=4, column=1, padx=5, pady=10, sticky="we")

    button1 = ttk.Button(frame_inbox2, text="Изменить данные", style="CustomButton.TButton",command=lambda:button1_clicked(host, port, user, password, db))
    button1.grid(row=5, column=1, padx=5, pady=10, sticky="we", rowspan=2)

    lsp.remote_control_db(host, port, user, password, db)