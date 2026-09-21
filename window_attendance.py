import tkinter as tk
from tkinter import ttk
from ttkthemes import ThemedTk
import logik_attendance as lat


def btn_att_clicked(kurs, facultet, number, discipline, table_attendance):
    lat.load_attendance(kurs, facultet, number, discipline, table_attendance)


def btn_att_pandas_clicked(kurs, facultet, number, discipline):
    lat.pivot_attendance(kurs, facultet, number, discipline)


def create_window_attendance(root):
    window_attendance = tk.Toplevel(root)  
    window_attendance.title("Посещаемость")
    window_attendance.geometry("700x450")
    window_attendance.resizable(True, True)
    window_attendance.configure(bg="#7FCCFF")

    window_attendance.grid_rowconfigure(0, weight=1)
    window_attendance.grid_columnconfigure(0, weight=1)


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

    name_disccipline = [
        'Выберите дисциплину',
        'Алгоритмы, структуры данных и инструментальные средства информационных систем',
        'Основы сбора и обработки больших данных',
        'Методы и средства проектирования информационных систем и технологий',
        'Вычислительные машины, комплексы, системы и сети',
        'Интеллектуальные информационные системы и технологии',
        'Разработка интеллектуальных мобильных приложений и чат-ботов',
        'Разработка цифровых сервисов на основе искусственного интеллекта',
        'Интеллектуальные информационные системы в менеджменте',
        'Архитектура интеллектуальных информационных систем',
        'Разработка игровых сценариев на С++',
        'Технологии больших данных'
        ]

    frame_main = ttk.Frame(window_attendance, style="Custom5.TFrame")

    frame_rc = ttk.Frame(frame_main, style="Custom5.TFrame")
    frame_rc.grid(row=0, column=0, sticky="ew", pady=5)

    combobox_course = ttk.Combobox(frame_rc, style="CustomCombobox6.TCombobox", font=("Arial", 12), width=10)
    combobox_course.grid(row=0, column=0, sticky="ew", padx=2, pady=2)

    combobox_facultet = ttk.Combobox(frame_rc, style="CustomCombobox6.TCombobox", font=("Arial", 12), width=10)
    combobox_facultet.grid(row=0, column=1, sticky="ew", padx=2, pady=2)

    combobox_number = ttk.Combobox(frame_rc, style="CustomCombobox6.TCombobox", font=("Arial", 12), width=10)
    combobox_number.grid(row=0, column=2, sticky="ew", padx=2, pady=2)
    
    combobox_discipline = ttk.Combobox(frame_rc, style="CustomCombobox6.TCombobox", font=("Arial", 12), values=name_disccipline, width=55)
    combobox_discipline.current(0)
    combobox_discipline.grid(row=0, column=3, sticky="ew", padx=2, pady=2)

    btn1 = ttk.Button(frame_rc, text="Загрузить посещаемость", style="CustomButton5.TButton", command=lambda:btn_att_clicked(combobox_course, combobox_facultet, combobox_number, combobox_discipline, table_d))
    btn1.grid(row=0, column=4, sticky="ew", padx=2, pady=2)

    btn2 = ttk.Button(frame_rc, text="Сохранить в файл", style="CustomButton5.TButton", command=lambda:btn_att_pandas_clicked(combobox_course, combobox_facultet, combobox_number, combobox_discipline))
    btn2.grid(row=0, column=5, sticky="ew", padx=2, pady=2)

    frame_table = ttk.Frame(frame_main, style="Custom6.TFrame", padding=5)
    frame_table.grid_rowconfigure(0, weight=1)
    frame_table.grid_columnconfigure(0, weight=1)
    frame_table.grid(row=1, column=0, sticky="nsew", pady=5)

    frame_table.grid_rowconfigure(0, weight=1)
    frame_table.grid_columnconfigure(0, weight=1)

    columns = ("№", "#", "Фамилия", "Имя", "Отчество", "Дата занятия", "Присутствие")
    table_d = ttk.Treeview(frame_table, columns=columns, show="headings")
    
    
    table_d.heading("№", text="№", anchor='w')
    table_d.heading("#", text="#", anchor='w')
    table_d.heading("Фамилия", text="Фамилия", anchor='w')
    table_d.heading("Имя", text="Имя", anchor='w')
    table_d.heading("Отчество", text="Отчество", anchor='w')
    table_d.heading("Дата занятия", text="Дата занятия", anchor='w')
    table_d.heading("Присутствие", text="Присутствие", anchor='w')

    table_d.grid(row=0, column=0, sticky="nsew")
    frame_main.grid(row=0, column=0, sticky="nsew")

    frame_main.grid_rowconfigure(1, weight=1)
    frame_main.grid_columnconfigure(0, weight=1)

    lat.get_list_course(combobox_course)
    lat.get_list_facultet(combobox_facultet)
    lat.get_list_number(combobox_number)