import json
import tkinter as tk
from tkinter import ttk
from ttkthemes import ThemedTk
import pandas as pd
from tkinter import filedialog
from tkinter.messagebox import OK, INFO, showinfo

#чтение настроек для удаленного доступа к базе данных
def remote_control_db(host, port, user, password, db):
    
    with open('settings_program.json', 'r', encoding='utf-8') as file:
        content = file.read()
        data = json.loads(content)
        host.insert(0, data["host"])
        port.insert(0, data["port"])
        user.insert(0, data["user"])
        password.insert(0, data["password"])
        db.insert(0, data["database"])


# изменение и сохранение настроек подключения к удаленной БД
def update_save_settings(host, port, user, password, db):
     with open('settings_program.json', 'r', encoding='utf-8') as file:
        content = file.read()
        data = json.loads(content)
        data["host"] = host.get()
        data["port"] = port.get()
        data["user"] = user.get()
        data["password"] = password.get()
        data["database"] = db.get()

        with open('settings_program.json', 'w', encoding='utf-8') as f:
            json.dump(data, f)