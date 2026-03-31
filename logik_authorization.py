import json
import pandas
import os

#проверка пользователя и вход в систему
def auth_user(login, password):
    
    with open('user_data.json', 'r', encoding='utf-8') as file:
        content = file.read()
        print(content)
        data = json.loads(content)
        check_login = data["login"]
        check_password = data["password"]

        print(check_password)
        print(check_login)
