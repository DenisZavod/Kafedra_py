import pandas as pd
from tkinter import filedialog
import json
import mysql.connector
from mysql.connector import Error
from tkinter.messagebox import OK, INFO, showinfo

def uploads_file():
    # Инициализируем переменные заранее, чтобы они были доступны в finally
    connection = None
    cursor = None
    
    file_path = filedialog.askopenfilename()
    
    # Проверка: если файл не выбран (пользователь нажал отмену)
    if not file_path:
        return

    df = pd.read_csv(file_path, delimiter=',')
    fio_df = df["ФИО"]
    print(fio_df)
    
    list_stud = list(df["ФИО"])
    print(list_stud)
    
    list_split_stud = []
    
    for person in list_stud:
        parts = person.split(' ', 2)
        if len(parts) == 3:
            list_split_stud.append(parts)
            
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
                query = "INSERT INTO students (Surname, Name, Oldname) VALUES (%s, %s, %s)"
                
                cursor.executemany(query, list_split_stud)
                connection.commit()
                showinfo(title="Уведомление АИС", message="Новый список студентов загружен в АИС!")
                
    except FileNotFoundError:
        showinfo(title="Уведомление АИС", message="Файл настроек settings_program.json не найден!")
        
    except Error as e:
        showinfo(title="Уведомление АИС", message="Сбой при подключении или выполнении запроса!")
        print(e)
        
    finally:
        # Добавлены проверки существования объектов перед закрытием
        if cursor is not None:
            cursor.close()
            
        if connection is not None and connection.is_connected():
            connection.close()