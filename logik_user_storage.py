import json
import tkinter as tk
from tkinter import ttk
from ttkthemes import ThemedTk
import pandas as pd
from tkinter import filedialog
from tkinter.messagebox import OK, INFO, showinfo


def load_user_storage(grade, attendance):
    
    with open('user_storage.json', 'r', encoding='utf-8') as file:
        content = file.read()
        data = json.loads(content)
        grade.insert(0, data["grade_storage"])
        attendance.insert(0, data["attendance_storage"])
        

def update_user_storage(grade, attendance):
     with open('user_storage.json', 'r', encoding='utf-8') as file:
        content = file.read()
        data = json.loads(content)
        data["grade_storage"] = grade.get()
        data["attendance_storage"] = attendance.get()

        with open('user_storage.json', 'w', encoding='utf-8') as f:
            json.dump(data, f)