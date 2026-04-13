import json
import pandas as pd
import os
from tkinter.messagebox import OK, INFO, showinfo
from tkinter import filedialog

import tkinter as tk
from tkinter import ttk
from ttkthemes import ThemedTk

import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders

import mimetypes
from email.message import EmailMessage


mail_sender = ''


def load_mail_book(trv):
    for item in trv.get_children():
        trv.delete(item)
    
    with open('user_contacts.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
        contacts_list = data.get("contact", [])
        df = pd.DataFrame(contacts_list)
        
        for index, row in df.iterrows():
            trv.insert("", tk.END, values=list(row))

def append_mail_contact(name_contact, mail_contact):
    with open('user_contacts.json', 'r', encoding='utf-8') as file:
        data = file.read()
        content = json.loads(data)
        
        new_contact = {}
        new_contact['name_contact'] = name_contact.get()
        new_contact['mail_contact'] = mail_contact.get()
        
        content["contact"].append(new_contact)
        
        with open("user_contacts.json", "w", encoding="utf-8") as f:
            json.dump(content, f, ensure_ascii=False, indent=4)
        
        name_contact.delete(0, tk.END)
        mail_contact.delete(0, tk.END)
        
def delete_contact(id_contact):
    with open('user_contacts.json', 'r', encoding='utf-8') as file:
        data = json.load(file)
        contacts = data["contact"]
        names_list = list(map(lambda x: x['name_contact'], data["contact"]))
    
        if id_contact in names_list:
            index = names_list.index(id_contact)
            del contacts[index]
            with open("user_contacts.json", "w", encoding="utf-8") as file:
                json.dump(data, file, ensure_ascii=False, indent=4)
                
def settings_smtp(login, password, smtp_addres, port):
    
    with open('smtp_server_settings.json', 'r', encoding='utf-8') as file:
        content = file.read()
        data = json.loads(content)
        login.insert(0, data["login"])
        password.insert(0, data["password"])
        smtp_addres.insert(0, data["smtp_addres"])
        port.insert(0, data["port"])


def update_save_settings(login, password, smtp_addres, port):
     with open('smtp_server_settings.json', 'r', encoding='utf-8') as file:
        content = file.read()
        data = json.loads(content)
        data["login"] = login.get()
        data["password"] = password.get()
        data["smtp_addres"] = smtp_addres.get()
        data["port"] = port.get()

        with open('smtp_server_settings.json', 'w', encoding='utf-8') as f:
            json.dump(data, f)
            

def get_list_contact(cmb):
    
    global mail_sender
    
    with open('user_contacts.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
        contacts_list = data.get("contact", [])
        cmb.config(values=[c['name_contact'] for c in contacts_list])
    
    
    
    def show_selected(event):
        global mail_sender
        name = cmb.get()
        mail_sender = next(c['mail_contact'] for c in contacts_list if c['name_contact'] == name)
        
    cmb.bind("<<ComboboxSelected>>", show_selected)
    

global list_file

list_file = []

def attach_a_file(table_file):
    
    global list_file
    file_path = filedialog.askopenfilename()
    list_file.append(file_path)
    
    for item in table_file.get_children():
        table_file.delete(item)
    
    for item in list_file:
        item = os.path.basename(item)
        table_file.insert('', 'end', values=(item,))
        

def send_mail_for_teacher(subject_mail, mail_message):
    try:
        with open('smtp_server_settings.json', 'r', encoding='utf-8') as file:
            data = json.load(file)
        
        msg = EmailMessage()
        msg["From"] = data["login"]
        msg["To"] = mail_sender
        msg["Subject"] = subject_mail.get()
        
        body_text = mail_message.get("1.0", "end-1c")
        msg.set_content(body_text, charset='utf-8')

        for file_path in list_file:
            filename = os.path.basename(file_path)
            
            mime_type, _ = mimetypes.guess_type(filename)
            if mime_type is None:
                mime_type = 'application/octet-stream'
            maintype, subtype = mime_type.split('/', 1)
            
            with open(file_path, "rb") as f:
                msg.add_attachment(
                    f.read(),
                    maintype=maintype,
                    subtype=subtype,
                    filename=filename
                )
        
        with smtplib.SMTP_SSL(data["smtp_addres"], data["port"]) as server:
            server.login(data["login"], data["password"])
            server.send_message(msg)
        
    except Exception as e:
        pass
    

def delete_file(id_file):
    del list_file[id_file]
