import tkinter as tk
from tkinter import ttk
from ttkthemes import ThemedTk
import window_settings_program as wsp
import window_user_settings as wus
import window_attendance as wat
import window_grade as wgr
import window_user_storage as wust
import window_mail as wml
import window_upload_form as wuf
import window_ai_assistant as waa

def btn_1cliked(root):
    wgr.create_window_grade(root)

def btn_2cliked(root):
    wat.create_window_attendance(root)

def btn_3cliked(root):
    wsp.create_window_settings_program(root)

def btn_4cliked(root):
    wus.create_window_user_settings(root)
    
def btn_5cliked(root):
    wust.create_window_user_storage(root)
    
def btn_6cliked(root):
   wml.create_window_mail(root)

def btn_7cliked(root):
   wuf.create_window_upload_form(root)
   
def btn_8cliked(root):
    waa.create_window_ai_assistant(root)

def create_window_main(root):
    window_main = tk.Toplevel(root)  
    window_main.title("АИС Кафедра")
    window_main.geometry("700x600")
    window_main.resizable(False, False)
    window_main.configure(bg="#7FCCFF")

    style2 = ttk.Style()
    style2.configure("Custom2.TFrame", background="#7FFFD4") 

    
    style2.configure(
        "CustomButton2.TButton",
        background="#FF8C00",
        foreground="white",
        relief="raised",
        borderwidth=1,
        padding=57,
        font=("Arial", 14, "bold")
    )
    
    
    style2.map(
        "CustomButton2.TButton", 
        background=[("active", "#B22222")],  
    )

    frame_main = ttk.Frame(window_main, style="Custom2.TFrame")
    frame_main.pack(expand=True, padx=10, pady=10, fill=tk.BOTH) 

    
    frame_main.grid_columnconfigure(0, weight=1)
    frame_main.grid_columnconfigure(1, weight=1)

    btn1 = ttk.Button(frame_main, text="Успеваемость", style="CustomButton2.TButton", command=lambda:btn_1cliked(root))
    btn1.grid(row=0, column=0, sticky="ew")

    btn2 = ttk.Button(frame_main, text="Посещаемость", style="CustomButton2.TButton", command=lambda:btn_2cliked(root))
    btn2.grid(row=0, column=1, sticky="ew")

    btn3 = ttk.Button(frame_main, text="Настройки УД", style="CustomButton2.TButton", command=lambda:btn_3cliked(root))
    btn3.grid(row=1, column=0, sticky="ew")

    btn4 = ttk.Button(frame_main, text="Конфигурация ПО", style="CustomButton2.TButton", command=lambda:btn_4cliked(root))
    btn4.grid(row=1, column=1, sticky="ew")
    
    btn5 = ttk.Button(frame_main, text="Каталоги пользователя", style="CustomButton2.TButton", command=lambda:btn_5cliked(root))
    btn5.grid(row=2, column=0, sticky="ew")
    
    btn6 = ttk.Button(frame_main, text="Рассылка ведомостей", style="CustomButton2.TButton", command=lambda:btn_6cliked(root))
    btn6.grid(row=2, column=1, sticky="ew")
    
    btn7 = ttk.Button(frame_main, text="Импорт списка", style="CustomButton2.TButton", command=lambda:btn_7cliked(root))
    btn7.grid(row=3, column=0, sticky="ew")
    
    btn8 = ttk.Button(frame_main, text="AI-ассистент", style="CustomButton2.TButton", command=lambda:btn_8cliked(root))
    btn8.grid(row=3, column=1, sticky="ew")