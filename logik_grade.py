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

def load_grade(course ,facultet, number, discipline, table_grade):

    for item in table_grade.get_children():
        table_grade.delete(item)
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
                query = "CALL grade_group_stud(%s, %s, %s, %s);"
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
                df_new = df.drop(['id_student', 'id_homework', 'info'], axis=1)
                df_new['ФИО студента'] = df[['Surname', 'Name', 'Oldname']].agg(' '.join, axis=1)     
                col_name = 'ФИО студента'
                temp_col = df_new.pop(col_name)
                df_new.insert(1, col_name, temp_col)
                df_new = df_new.drop(['Surname', 'Name', 'Oldname'], axis=1)
                print(df_new)

                for row in df_new.itertuples(index=False):
                    table_grade.insert("", tk.END, values=row)
                
    except Error as e:
        showinfo(title="Уведомление АИС", message="Сбой при подключении!")
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()
            
            
def pivot_grade(course ,facultet, number, discipline):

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
                query = "CALL grade_group_stud(%s, %s, %s, %s);"
                data_sql = (
                    course.get(),
                    facultet.get(),
                    number.get(),
                    discipline.get()
                )
                cursor.execute(query, data_sql)
                rows = cursor.fetchall()
                columns = [i[0] for i in cursor.description]
                
                connection2 = mysql.connector.connect(
                        host=data['host'],
                        port=data['port'],
                        user=data['user'],
                        password=data['password'],
                        database=data['database']
                    )
                
                if connection2.is_connected():
                    cursor2 = connection2.cursor()
                    query2 = "CALL get_homework_tcp(%s, %s, %s, %s);"
                    data_sql2 = (
                        course.get(),
                        facultet.get(),
                        number.get(),
                        discipline.get()
                    )
                    cursor2.execute(query2, data_sql2)
                    rows2 = cursor2.fetchall()
                    columns2 = [i[0] for i in cursor2.description]
                    
                    df_order = pd.DataFrame(rows2, columns=columns2)   
                    names_list = df_order['name_work'].tolist()
                    
                    order = {name: index + 1 for index, name in enumerate(names_list)}

                    df = pd.DataFrame(rows, columns=columns)
                    df_new = df.drop(['id_student', 'id_homework', 'info'], axis=1)
                    df_new['ФИО студента'] = df[['Surname', 'Name', 'Oldname']].agg(' '.join, axis=1)     
                    col_name = 'ФИО студента'
                    temp_col = df_new.pop(col_name)
                    df_new.insert(1, col_name, temp_col)
                    df_new = df_new.drop(['Surname', 'Name', 'Oldname'], axis=1)
                    df_new = df_new.drop(['idstudenthomework'], axis=1)
                    
                    df_new['result'] = 'Зачет'
                    

                    pivot_table = df_new.pivot_table(
                            index='ФИО студента',
                            columns='name_work',
                            values='result',
                            aggfunc='first',            
                            fill_value=''
                        )
                
                    correct_columns_order = sorted(order, key=order.get)
                    pivot_table = pivot_table.reindex(columns=correct_columns_order)
                    
                    with open('user_storage.json', 'r', encoding='utf-8') as file:
                        content = file.read()
                        data = json.loads(content)
                        grade_folder=data['grade_storage']
                        os.makedirs(grade_folder, exist_ok=True)
                        file_name = "Успеваемость " + course.get() + "-" + facultet.get() + "-" + number.get() + " " + discipline.get() +  ".xlsx"

                        # Формируем полный путь к файлу
                        file_path = os.path.join(grade_folder, file_name)
                        pivot_table.to_excel(file_path)
                        
                        df_update = pd.read_excel(file_path, sheet_name=0)
                        new_columns = [df_update.columns[0]]
                        for i in range(1, len(df_update.columns)):
                            new_columns.append(f'ЛР {i}')
                        
                        df_update.columns = new_columns
                        df_update.to_excel(file_path, index=False)
                        
                        wb = load_workbook(file_path)
                        ws = wb.active
                        ws.column_dimensions['A'].width = 40
                        ws.freeze_panes = 'B1'
                        wb.save(file_path)
                        wb.close()
                        

                
    except Error as e:
        showinfo(title="Уведомление АИС", message="Сбой при подключении!")
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()