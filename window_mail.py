import tkinter as tk
from tkinter import ttk
from ttkthemes import ThemedTk
import logik_mail as lmail

def button_plus_clicked(table_file):
    lmail.attach_a_file(table_file)


def button_send_clicked(subject_mail, mail_message):
   lmail.send_mail_for_teacher(subject_mail, mail_message)   

def button1_clicked(login, password, smtp_adress, port):
    lmail.update_save_settings(login, password, smtp_adress, port)

def button33_clicked(name_contact, name_mail, table_mail):
    lmail.append_mail_contact(name_contact, name_mail)
    lmail.load_mail_book(table_mail)
    
def button22_clicked(table_mail):
    lmail.load_mail_book(table_mail)

def create_window_mail(root):
    window_mail = tk.Toplevel(root)  
    window_mail.title("Рассылка отчетов")
    window_mail.geometry("700x570")
    window_mail.resizable(True, True)
    window_mail.configure(bg="#7FCCFF")

    window_mail.grid_rowconfigure(0, weight=1)
    window_mail.grid_columnconfigure(0, weight=1)
    
    style6 = ttk.Style()
    style6.configure("Custom7.TFrame", background="#7FCCFF", padding=5)
    style6.configure("Custom8.TFrame", background="#7FFFD4")
    style6.configure("Custom7.TLabel", font=('Arial', 14, 'bold'), background="#7FCCFF")

    style6.configure(
        "CustomButton7.TButton",
        background="#FF8C00",
        foreground="white",
        relief="raised",
        borderwidth=1,
        padding=0,
        font=("Arial", 12, "bold")
    )
    
    
    style6.map(
        "CustomButton7.TButton", 
        background=[("active", "#B22222")],  
    )

    style6.configure(
        "CustomCombobox7.TCombobox",
        padding=2,
        font=("Arial", 12, "bold")
        
    ) 
    
    
    notebook = ttk.Notebook(window_mail)
    notebook.pack(expand=True, fill=tk.BOTH)
    
    frame1 = ttk.Frame(notebook, style="Custom7.TFrame")
    frame2 = ttk.Frame(notebook, style="Custom7.TFrame")
    frame3 = ttk.Frame(notebook, style="Custom7.TFrame")
    
    notebook.add(frame1, text="Отправить отчет")
    notebook.add(frame3, text="Контакты")
    notebook.add(frame2, text="Настройки почтового сервера")
    
    frame_user_setting = ttk.Frame(frame2, style="Custom.TFrame")
    frame_user_setting.pack(expand=True, padx=10, pady=10) 


    frame_inbox3 = ttk.Frame(frame_user_setting, style="Custom.TFrame")
    frame_inbox3.pack(padx=10, pady=10) 

    frame_inbox3.grid_columnconfigure(1, weight=1, minsize=250)

    llogin = ttk.Label(frame_inbox3, text='login:', style="Custom7.TLabel")
    llogin.grid(row=0, column=0, padx=5, pady=10, sticky="e") 

    login = ttk.Entry(frame_inbox3, style="Custom4.TEntry", font=('Arial', 16))
    login.grid(row=0, column=1, padx=5, pady=10, sticky="we") 


    lpassword = ttk.Label(frame_inbox3, text='password:', style="Custom7.TLabel")
    lpassword.grid(row=1, column=0, padx=5, pady=10, sticky="e")  

    password = ttk.Entry(frame_inbox3, style="Custom4.TEntry", font=('Arial', 16))
    password.grid(row=1, column=1, padx=5, pady=10, sticky="we") 
    
    lsmtp = ttk.Label(frame_inbox3, text='smtp adress:', style="Custom7.TLabel")
    lsmtp.grid(row=2, column=0, padx=5, pady=10, sticky="we") 
    
    smtp_adress = ttk.Entry(frame_inbox3, style="Custom4.TEntry", font=('Arial', 16))
    smtp_adress.grid(row=2, column=1, padx=5, pady=10, sticky="we") 
    
    lp = ttk.Label(frame_inbox3, text='port:', style="Custom7.TLabel")
    lp.grid(row=3, column=0, padx=5, pady=10, sticky="e") 
    
    port = ttk.Entry(frame_inbox3, style="Custom4.TEntry", font=('Arial', 16))
    port.grid(row=3, column=1, padx=5, pady=10, sticky="we") 


    button1 = ttk.Button(frame_inbox3, text="Изменить данные", style="CustomButton.TButton", command=lambda:button1_clicked(login, password, smtp_adress, port))
    button1.grid(row=4, column=1, padx=5, pady=10, sticky="we", rowspan=2)
    
    frame_user_contact = ttk.Frame(frame3, style="Custom7.TFrame")
    frame_user_contact.pack(expand=True, fill=tk.BOTH, padx=10, pady=10)

    frame_contacts_container = ttk.Frame(frame_user_contact)
    frame_contacts_container.pack(expand=True, fill=tk.BOTH)

    frame_contacts_list = ttk.Frame(frame_contacts_container, style="Custom8.TFrame")
    frame_contacts_list.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)

    button22 = ttk.Button(
        frame_contacts_list,
        text="Почтовая книжка",
        style="CustomButton7.TButton",
        command=lambda:button22_clicked(table_mail)
    )
    button22.pack(anchor="nw", padx=10, pady=5) 
    
    columns = ("Контакт", "Почта")
    table_mail = ttk.Treeview(frame_contacts_list, columns=columns, show="headings")
    
    def create_context_menu(tree):
    
        context_menu = tk.Menu(tree, tearoff=0)
        
        def delete_item():
            selected_item = tree.selection()
            selected_item = selected_item[0] # Если выделено несколько, берем первый. Если только один - все равно работает
            values = tree.item(selected_item, 'values')  # Получаем значения из столбцов
            id_d = values[0]
            lmail.delete_contact(id_d)
            tree.delete(selected_item)
           
        context_menu.add_command(label="Удалить запись", command=delete_item)

        return context_menu
    
    def show_context_menu(event):
       
        selected_item = table_mail.identify_row(event.y)  # Определяем, над какой строкой кликнули
        if selected_item: # проверяем что кликнули над елементом
            table_mail.selection_set(selected_item) # выделяем строку
            context_menu.post(event.x_root, event.y_root)

        else:
            # Если щелкнуто вне элементов Treeview, снимаем выделение
            table_mail.selection_remove(table_mail.selection())
            
    context_menu = create_context_menu(table_mail)
    table_mail.bind("<Button-3>", show_context_menu)
    
    
    table_mail.heading("Контакт", text="Контакт", anchor='w')
    table_mail.heading("Почта", text="Почта", anchor='w')
    table_mail.pack(expand=True, fill=tk.BOTH)

    frame_contacts_editor = ttk.Frame(frame_contacts_container, style="Custom8.TFrame")
    frame_contacts_editor.grid(row=0, column=1, sticky="nsew", padx=5, pady=5)

    button33 = ttk.Button(
        frame_contacts_editor,
        text="Добавить контакт",
        style="CustomButton7.TButton",
        command=lambda:button33_clicked(name_contact, name_mail, table_mail)
    )
    button33.pack(anchor="nw", padx=10, pady=5) 
    
    label_ins = ttk.Label(
        frame_contacts_editor,
        text="Введите имя контакта",
        style="Custom7.TLabel"
    )
    label_ins.pack(anchor="nw", padx=10, pady=5) 
    
    name_contact = ttk.Entry(
        frame_contacts_editor,
        style="Custom4.TEntry",
        font=('Arial', 14),
        width=32
    )
    name_contact.pack(anchor="nw", padx=10, pady=5)
    
    label_mail = ttk.Label(
        frame_contacts_editor,
        text="Введите адрес почты",
        style="Custom7.TLabel"
    )
    label_mail.pack(anchor="nw", padx=10, pady=5)
    
    name_mail = ttk.Entry(
        frame_contacts_editor,
        style="Custom4.TEntry",
        font=('Arial', 14),
        width=32
    )
    name_mail.pack(anchor="nw", padx=10, pady=5)


    frame_contacts_container.grid_columnconfigure(0, weight=1) # Левый столбец
    frame_contacts_container.grid_columnconfigure(1, weight=1) # Правый столбец
    frame_contacts_container.grid_rowconfigure(0, weight=1)
    
    
    #1 вкладка (отправка почты)
    
    frame_user_send_mail = ttk.Frame(frame1, style="Custom7.TFrame")
    frame_user_send_mail.pack(expand=True, fill=tk.BOTH, padx=10, pady=10)

    frame_send_mail_container = ttk.Frame(frame_user_send_mail, style="Custom7.TFrame")
    frame_send_mail_container.pack(expand=True, fill=tk.BOTH)
    
    mail_to_label = ttk.Label(frame_send_mail_container, text='Кому', style="Custom7.TLabel")
    mail_to_label.pack(anchor="nw", padx=10, pady=5) 
    
    mail_to = ttk.Combobox(frame_send_mail_container, style="CustomCombobox6.TCombobox", font=("Arial", 12), width=35)
    mail_to.pack(anchor="nw", padx=10, pady=5)
    
    mail_subject_label = ttk.Label(frame_send_mail_container, text='Тема', style="Custom7.TLabel")
    mail_subject_label.pack(anchor="nw", padx=10, pady=5)
    
    subject_mail = ttk.Entry(
        frame_send_mail_container,
        style="Custom4.TEntry",
        font=('Arial', 14),
        width=70
    )
    subject_mail.pack(anchor="nw", padx=10, pady=5) 
    
    mail_message_label = ttk.Label(frame_send_mail_container, text='Текст письма', style="Custom7.TLabel")
    mail_message_label.pack(anchor="nw", padx=10, pady=5) 
    
    mail_message = tk.Text(
        frame_send_mail_container,
        font=('Arial', 14),
        height=5,
        width=70,
        wrap="word"
    )
    mail_message.pack(anchor="nw", padx=10, pady=5)
    
    button_plus_file = ttk.Button(
        frame_send_mail_container,
        text="Прикрепить файл",
        style="CustomButton7.TButton",
        command=lambda:button_plus_clicked(table_file)
    )
    button_plus_file.pack(anchor="nw", padx=10, pady=5)
    
    include_file = ttk.Label(frame_send_mail_container, text='Вложения', style="Custom7.TLabel")
    include_file.pack(anchor="nw", padx=10, pady=5)
    
    columns_file = ("Файл")
    table_file = ttk.Treeview(frame_send_mail_container, columns=columns_file, show="headings", height=4)
    table_file.heading("Файл", text="Файл", anchor='center')
    table_file.column('Файл', width=450, anchor='center')
    table_file.pack(expand=True, fill=tk.Y, anchor='w')
    
    button_send = ttk.Button(
        frame_send_mail_container,
        text="Отправить сообщение",
        style="CustomButton7.TButton",
        command=lambda:button_send_clicked(subject_mail, mail_message)
    )
    button_send.pack(anchor="e", padx=10, pady=5)
    
    
    def create_context_menu_tf(tree):
    
        context_menu_tf = tk.Menu(tree, tearoff=0)
        
        def delete_item():
            selected_item = tree.selection()
            selected_item = selected_item[0] # Если выделено несколько, берем первый. Если только один - все равно работает
            row_index = tree.index(selected_item)
            lmail.delete_file(row_index)
            tree.delete(selected_item)
           
        context_menu_tf.add_command(label="Удалить запись", command=delete_item)

        return context_menu_tf
    
    def show_context_menu_tf(event):
       
        selected_item = table_file.identify_row(event.y)  # Определяем, над какой строкой кликнули
        if selected_item: # проверяем что кликнули над елементом
            table_file.selection_set(selected_item) # выделяем строку
            context_menu_tf.post(event.x_root, event.y_root)

        else:
            # Если щелкнуто вне элементов Treeview, снимаем выделение
            table_file.selection_remove(table_file.selection())
            
    context_menu_tf = create_context_menu_tf(table_file)
    table_file.bind("<Button-3>", show_context_menu_tf)
    
    
    
    lmail.load_mail_book(table_mail)
    lmail.settings_smtp(login, password, smtp_adress, port)
    lmail.get_list_contact(mail_to)