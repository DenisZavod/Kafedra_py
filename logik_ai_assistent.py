import pymorphy3
import json
import mysql.connector
from mysql.connector import Error
from tkinter.messagebox import OK, INFO, showinfo
from datetime import date
import pandas as pd

import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders

import mimetypes
from email.message import EmailMessage

def ai_assistant(user_comand):
    
    connection = None
    cursor = None
    
    morph = pymorphy3.MorphAnalyzer()
    commands = ["опубликовать", "написать", "выложить", "создать", "добавить"]
    class_room_commands = ["указать", "обозначить", "сообщить"]
    
    if ":" in user_comand:
            parts = user_comand.split(":", 1)
            
            command_part = parts[0]
            announcement = parts[1].strip()
            
            for word in command_part.split():
                lemma = morph.parse(word)[0].normal_form
                if lemma in commands:
                    return {
                        "intent": "publish",
                        "text": announcement
                    }
                
                elif lemma in class_room_commands:
                    return{
                        "intent": "class_room",
                        "class_room_text": announcement
                    }             
    
    return None

def send_post(text_post):
    today = date.today()
    formatted_date = f"{today:%Y-%m-%d}"
    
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
                        query = f"CALL insert_news('{text_post}' , '{formatted_date}')"
                        
                        cursor.execute(query)
                        connection.commit()
                        
                        query_2 = "CALL mass_mail_stud()"
                        cursor.execute(query_2)
                        rows = cursor.fetchall()
                        columns = [i[0] for i in cursor.description]
                        df = pd.DataFrame(rows, columns=columns)
                        print(df)
                        with open('smtp_server_settings.json', 'r', encoding='utf-8') as file:
                                    data = json.load(file)
                                    
                        for row in df.itertuples(index=False):
                            msg = EmailMessage()
                            msg["From"] = data["login"]
                            msg["To"] = row
                            msg["Subject"] = 'На kafedra.ru.tuna.am выложено новое объявление'
                                    
                            body_text = "<h1 align='center'>Уведомление от кафедры</h1></br></br><p align='center'>На сайте опубликовано новое объявление! <br> Ознакомиться с ним можно в <a href='https://kafedra.ru.tuna.am/my_lk.html'>личном кабинете</a> или на странице <a href='kafedra.ru.tuna.am'>кафедры</a></p>"
                            msg.add_alternative(body_text, subtype='html', charset='utf-8')
                            
                            with smtplib.SMTP_SSL(data["smtp_addres"], data["port"]) as server:
                                        server.login(data["login"], data["password"])
                                        server.send_message(msg)
                        
                        showinfo(title="Уведомление АИС", message="Ваше объявлено выложено на сайте!")
                        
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
            
def class_room_location(class_room):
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
                            query = f"CALL update_status_loc('1' , '{class_room}')"
                            
                            cursor.execute(query)
                            connection.commit()
                            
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