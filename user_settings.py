import json
import hashlib
import tkinter as tk
from tkinter import ttk
from ttkthemes import ThemedTk
import pandas as pd
from tkinter import filedialog
from tkinter.messagebox import OK, INFO, showinfo

#чтение локальных настроек
def user_data(login):
    
    with open('user_data.json', 'r', encoding='utf-8') as file:
        content = file.read()
        data = json.loads(content)
        login.insert(0, data["login"])


# изменение и сохранение локальных настроек
def update_save_settings(login, password):
     with open('user_data.json', 'r', encoding='utf-8') as file:
        content = file.read()
        data = json.loads(content)
        byte_data = password.get().encode('utf-8')
        md5_hash = hashlib.md5(byte_data).hexdigest()
        data["login"] = login.get()
        data["password"] = md5_hash

        with open('user_data.json', 'w', encoding='utf-8') as f:
            json.dump(data, f)