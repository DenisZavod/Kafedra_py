import mysql.connector
from mysql.connector import Error
import json
import pandas as pd
import os
from tkinter.messagebox import OK, INFO, showinfo

import tkinter as tk
from tkinter import ttk
from ttkthemes import ThemedTk

from openpyxl import load_workbook
from openpyxl.utils import get_column_letter




def get_list_course(cmb):



    try:

        with open('settings_program.json', 'r', encoding='utf-8') as file:
            content = file.read()
            data = json.loads(content)
            connection = mysql.connector.connect(
                host=data['host'],
                port=data['port'],
                user=data['user'],
                password=data['password'],
                database=data['database']
            )
            if connection.is_connected():
                cursor = connection.cursor()
                cursor.execute("CALL load_course();")
                rows = cursor.fetchall()
                names_list = list(rows)
                names_list.insert(0, 'Курс')
                cmb.config(values=names_list)
                cmb.current(0)
    except Error as e:
        showinfo(title="Уведомление АИС", message="Сбой при подключении!")
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()

def get_list_facultet(cmb):



    try:

        with open('settings_program.json', 'r', encoding='utf-8') as file:
            content = file.read()
            data = json.loads(content)
            connection = mysql.connector.connect(
                host=data['host'],
                port=data['port'],
                user=data['user'],
                password=data['password'],
                database=data['database']
            )
            if connection.is_connected():
                cursor = connection.cursor()
                cursor.execute("CALL load_faculty();")
                rows = cursor.fetchall()
                names_list = list(rows)
                names_list.insert(0, 'Факультет')
                cmb.config(values=names_list)
                cmb.current(0)
    except Error as e:
        showinfo(title="Уведомление АИС", message="Сбой при подключении!")
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()


def get_list_number(cmb):



    try:

        with open('settings_program.json', 'r', encoding='utf-8') as file:
            content = file.read()
            data = json.loads(content)
            connection = mysql.connector.connect(
                host=data['host'],
                port=data['port'],
                user=data['user'],
                password=data['password'],
                database=data['database']
            )
            if connection.is_connected():
                cursor = connection.cursor()
                cursor.execute("CALL load_number();")
                rows = cursor.fetchall()
                names_list = list(rows)
                names_list.insert(0, 'Группа')
                cmb.config(values=names_list)
                cmb.current(0)
    except Error as e:
        showinfo(title="Уведомление АИС", message="Сбой при подключении!")
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()


def load_attendance(course ,facultet, number, discipline, table_attendance):

    for item in table_attendance.get_children():
        table_attendance.delete(item)
    try:

        with open('settings_program.json', 'r', encoding='utf-8') as file:
            content = file.read()
            data = json.loads(content)
            connection = mysql.connector.connect(
                host=data['host'],
                port=data['port'],
                user=data['user'],
                password=data['password'],
                database=data['database']
            )
            if connection.is_connected():
                cursor = connection.cursor()
                query = "CALL magazin_group(%s, %s, %s, %s);"
                data_sql = (
                    course.get(),
                    facultet.get(),
                    number.get(),
                    discipline.get()
                )
                cursor.execute(query, data_sql)
                rows = cursor.fetchall()

                for row in rows:
                    table_attendance.insert("", tk.END, values=row)
                print(rows)
                
    except Error as e:
        showinfo(title="Уведомление АИС", message="Сбой при подключении!")
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()


def pivot_attendance(course ,facultet, number, discipline):

    try:

        with open('settings_program.json', 'r', encoding='utf-8') as file:
            content = file.read()
            data = json.loads(content)
            connection = mysql.connector.connect(
                host=data['host'],
                port=data['port'],
                user=data['user'],
                password=data['password'],
                database=data['database']
            )
            if connection.is_connected():
                cursor = connection.cursor()
                query = "CALL attendance_tcp(%s, %s, %s, %s);"
                data_sql = (
                    course.get(),
                    facultet.get(),
                    number.get(),
                    discipline.get()
                )
                cursor.execute(query, data_sql)
                rows = cursor.fetchall()

                columns = [i[0] for i in cursor.description]
                df = pd.DataFrame(rows, columns=columns)

                df['dt_att'] = pd.to_datetime(df['dt_att'], format='%d.%m.%Y') 

                pivot_table = df.pivot_table(
                        index='ФИО_студента',
                        columns='dt_att',
                        values='metka',
                        aggfunc='first',            
                        fill_value=''
                    )
                
                pivot_table.columns = pivot_table.columns.strftime('%d.%m.%Y')

                print(pivot_table)
                
                with open('user_storage.json', 'r', encoding='utf-8') as file:
                    content = file.read()
                    data = json.loads(content)
                    attendance_folder=data['attendance_storage']
                    os.makedirs(attendance_folder, exist_ok=True)
                    file_name = "Посещаемость " + course.get() + "-" + facultet.get() + "-" + number.get() + " " + discipline.get() +  ".xlsx"

                    # Формируем полный путь к файлу
                    file_path = os.path.join(attendance_folder, file_name)
                    pivot_table.to_excel(file_path)
                    
                    wb = load_workbook(file_path)
                    ws = wb.active
                    ws.column_dimensions['A'].width = 40
                    
                    for i in range(2, ws.max_column + 1):
                        col_letter = get_column_letter(i)
                        ws.column_dimensions[col_letter].width = 15
                    
                    ws.freeze_panes = 'B1'
                    wb.save(file_path)
                    wb.close()

                
    except Error as e:
        showinfo(title="Уведомление АИС", message="Сбой при подключении!")
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()
    