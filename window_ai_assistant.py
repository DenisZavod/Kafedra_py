import tkinter as tk
from tkinter import ttk
from ttkthemes import ThemedTk
from tkinter.messagebox import OK, INFO, showinfo
import logik_ai_assistent as las

def button_ai_in_clicked(input_text):
    result = las.ai_assistant(input_text.get("1.0", "end-1c").strip())
    if result['intent'] == 'publish':
        las.send_post(result['text'])
    
    elif result['intent'] == 'class_room':
        las.class_room_location(result['class_room_text'])
    
def create_window_ai_assistant(root):
    window_ai_assistant = tk.Toplevel(root)  
    
    try:
        style_sync = ttk.Style(window_ai_assistant)
        style_sync.theme_use(root.theme_use())
    except Exception:
        pass

    window_ai_assistant.title("ИИ-ассистент")
    window_ai_assistant.geometry("700x450")
    window_ai_assistant.resizable(True, True)
    
   
    window_ai_assistant.grid_rowconfigure(0, weight=1)
    window_ai_assistant.grid_columnconfigure(0, weight=1)
    
    style5 = ttk.Style()
    style5.configure("Custom6.TFrame", background="#FF7FD9", padding=5) # Сделаем фон заметным
    style5.configure("Custom7.TLabel", font=('Arial', 14, 'bold'), background="#7FCCFF")
    style5.configure("CustomButton5.TButton", background="#FF8C00", foreground="white", font=("Arial", 12, "bold"))
    style5.map("CustomButton5.TButton", background=[("active", "#B22222")])
    style5.configure("CustomCombobox6.TCombobox", padding=2, font=("Arial", 12, "bold"))
    
    ai_frame = ttk.Frame(window_ai_assistant, style="Custom6.TFrame")
    ai_frame.pack(expand=True, fill=tk.BOTH, padx=10, pady=10) # Добавляем fill=BOTH
    
    ai_frame.grid_columnconfigure(1, weight=1) # Колонка 1 (текстовое поле) гибкая
    ai_frame.grid_rowconfigure(1, weight=1)    # Строка 1 (текстовое поле) гибкая
    
    ai_label = ttk.Label(ai_frame, text='Ваш ИИ-ассистент', style="Custom7.TLabel")
    ai_label.grid(row=0, column=0, columnspan=2, padx=5, pady=10, sticky="w") 
    
    ai_portal = tk.Text(
        ai_frame, 
        font=('Arial', 14), 
        height=10,
        wrap="word"
    )
   
    ai_portal.grid(row=1, column=0, columnspan=2, padx=5, pady=10, sticky="new")
    
    button_ai_in = ttk.Button(
            ai_frame,
            text="ИИ-запрос",
            style="CustomButton5.TButton",
            command=lambda:button_ai_in_clicked(ai_portal)
        )
    button_ai_in.grid(row=2, column=0, columnspan=2, padx=5, pady=10, sticky="ew")
    