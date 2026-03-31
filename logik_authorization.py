import json
import hashlib

import tkinter as tk
from tkinter import ttk
from ttkthemes import ThemedTk
import pandas as pd
from tkinter import filedialog
from tkinter.messagebox import OK, INFO, showinfo

import window_main

#проверка пользователя и вход в систему
def auth_user(login, password , root):
    
    with open('user_data.json', 'r', encoding='utf-8') as file:
        content = file.read()
        print(content)
        data = json.loads(content)
        check_login = data["login"]
        check_password = data["password"]
        byte_data = password.get().encode('utf-8')
        md5_hash = hashlib.md5(byte_data).hexdigest()

        if  (login.get() != check_login)  or  (md5_hash != check_password):
            print("Неверный пароль!")
        
        else:
            print("Все хорошо!")
            window_main.create_window_main(root)


        print(check_password)
        print(check_login)
