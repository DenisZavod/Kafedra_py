import tkinter as tk
from tkinter import ttk
from ttkthemes import ThemedTk
import logik_upload_form as luf

def btn1_clicked():
    luf.uploads_file()

def create_window_upload_form(root):
    window_upload_form = tk.Toplevel(root)  
    window_upload_form.title("Загрузка списка студентов")
    window_upload_form.geometry("700x450")
    window_upload_form.resizable(True, True)
    window_upload_form.configure(bg="#7FCCFF")

    window_upload_form.grid_rowconfigure(0, weight=1)
    window_upload_form.grid_columnconfigure(0, weight=1)
    
    style5 = ttk.Style()
    style5.configure("Custom5.TFrame", background="#7FFFD4", padding=5)
    style5.configure("Custom6.TFrame", background="#FF7FD9")
    
    style5.configure(
            "CustomButton5.TButton",
            background="#FF8C00",
            foreground="white",
            relief="raised",
            borderwidth=1,
            padding=0,
            font=("Arial", 12, "bold")
        )
        
        
    style5.map(
            "CustomButton5.TButton", 
            background=[("active", "#B22222")],  
        )
    
    style5.configure(
            "CustomCombobox6.TCombobox",
            padding=2,
            font=("Arial", 12, "bold")
            
        )
    
    frame1 = ttk.Frame(window_upload_form, style="Custom5.TFrame")
    frame1.pack(expand=True, fill="both", padx=10, pady=10)
    
    btn1 = ttk.Button(frame1, text="Загрузить данные из файла", style="CustomButton5.TButton", command=lambda:btn1_clicked())
    btn1.grid(row=0, column=0, sticky="ew", padx=10, pady=10)