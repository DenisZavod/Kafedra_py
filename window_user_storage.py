import tkinter as tk
from tkinter import ttk
from ttkthemes import ThemedTk
from tkinter import filedialog
from tkinter.messagebox import OK, INFO, showinfo
import logik_user_storage as lus


def button1_clicked(grade, attendance):
    lus.update_user_storage(grade, attendance)
    showinfo(title="Уведомление АИС", message="Изменения сохранены!")


def create_window_user_storage(root):
    
    window_user_storage = tk.Toplevel(root)  
    window_user_storage.title("Настройки пользовательских каталогов")
    window_user_storage.geometry("700x450")
    window_user_storage.resizable(False, False)
    window_user_storage.configure(bg="#7FCCFF")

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

    frame_setting = ttk.Frame(window_user_storage, style="Custom3.TFrame")
    frame_setting.pack(expand=True, padx=10, pady=10) 


    frame_inbox3 = ttk.Frame(frame_setting, style="Custom3.TFrame")
    frame_inbox3.pack(padx=10, pady=10) 

    frame_inbox3.grid_columnconfigure(1, weight=1, minsize=350)

    lgrade_folder = ttk.Label(frame_inbox3, text='Каталог для успеваемости', style="Custom1.TLabel")
    lgrade_folder.grid(row=0, column=0, padx=5, pady=10, sticky="e") 

    grade_folder = ttk.Entry(frame_inbox3, style="Custom.TEntry", font=('Arial', 16))
    grade_folder.grid(row=0, column=1, padx=5, pady=10, sticky="we") 

    lattendance_folder = ttk.Label(frame_inbox3, text='Каталог для посещаемости', style="Custom1.TLabel")
    lattendance_folder.grid(row=1, column=0, padx=5, pady=10, sticky="e") 

    attendance_folder = ttk.Entry(frame_inbox3, style="Custom.TEntry", font=('Arial', 16))
    attendance_folder.grid(row=1, column=1, padx=5, pady=10, sticky="we") 


    button1 = ttk.Button(frame_inbox3, text="Сохранить данные", style="CustomButton.TButton",command=lambda:button1_clicked(grade_folder, attendance_folder))
    button1.grid(row=5, column=1, padx=5, pady=10, sticky="we")
    
    lus.load_user_storage(grade_folder, attendance_folder)