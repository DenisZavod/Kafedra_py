import tkinter as tk
from tkinter import ttk
from ttkthemes import ThemedTk
import logik_attendance as lat
import logik_grade as lgrd


def btn_grade_clicked(kurs, facultet, number, discipline, table_grade):
    lgrd.load_grade(kurs, facultet, number, discipline, table_grade)


def btn_grade_pandas_clicked(kurs, facultet, number, discipline):
    lgrd.pivot_grade(kurs, facultet, number, discipline)

def create_window_grade(root):
    window_grade = tk.Toplevel(root)  
    window_grade.title("Успеваемость")
    window_grade.geometry("700x450")
    window_grade.resizable(True, True)
    window_grade.configure(bg="#7FCCFF")

    window_grade.grid_rowconfigure(0, weight=1)
    window_grade.grid_columnconfigure(0, weight=1)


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

    frame_main = ttk.Frame(window_grade, style="Custom5.TFrame")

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

    btn1 = ttk.Button(frame_rc, text="Загрузить успеваемость", style="CustomButton5.TButton", command=lambda:btn_grade_clicked(combobox_course, combobox_facultet, combobox_number, combobox_discipline, table_d))
    btn1.grid(row=0, column=4, sticky="ew", padx=2, pady=2)

    btn2 = ttk.Button(frame_rc, text="Сохранить в файл", style="CustomButton5.TButton", command=lambda:btn_grade_pandas_clicked(combobox_course, combobox_facultet, combobox_number, combobox_discipline))
    btn2.grid(row=0, column=5, sticky="ew", padx=2, pady=2)

    frame_table = ttk.Frame(frame_main, style="Custom6.TFrame", padding=5)
    frame_table.grid_rowconfigure(0, weight=1)
    frame_table.grid_columnconfigure(0, weight=1)
    frame_table.grid(row=1, column=0, sticky="nsew", pady=5)

    frame_table.grid_rowconfigure(0, weight=1)
    frame_table.grid_columnconfigure(0, weight=1)

    columns = ("#", "ФИО студента", "Название работы", "Результат")
    table_d = ttk.Treeview(frame_table, columns=columns, show="headings")
    
    
    
    table_d.heading("#", text="#", anchor='w')
    table_d.heading("ФИО студента", text="ФИО студента", anchor='w')
    table_d.heading("Название работы", text="Название работы", anchor='w')
    table_d.heading("Результат", text="Результат", anchor='w')

    table_d.grid(row=0, column=0, sticky="nsew")
    frame_main.grid(row=0, column=0, sticky="nsew")

    frame_main.grid_rowconfigure(1, weight=1)
    frame_main.grid_columnconfigure(0, weight=1)

    lat.get_list_course(combobox_course)
    lat.get_list_facultet(combobox_facultet)
    lat.get_list_number(combobox_number) 