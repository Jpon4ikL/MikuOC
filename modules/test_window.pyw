from tkinter import *

def open_window(root):
    window = Toplevel(root)
    window.transient(root)
    window.resizable(False, False)
    window.title("Блокнот")
    window['bg'] = 'grey40'

    root.update_idletasks()
    x = root.winfo_x() + 50
    y = root.winfo_y() + 100
    window.geometry(f"+{x}+{y}")

    alert = None
    def Alert():
        nonlocal alert
        if alert is not None and alert.winfo_exists():
            alert.destroy()
        alert = Toplevel(window)
        alert.transient(window)
        alert.resizable(False, False)
        alert.title('ошибка')
        alert.geometry(f'300x100+{x+50}+{y+70}')
        alert['bg'] = 'grey40'
        Label(alert, text='введите имя файла \nперед открытием или сохранением', bg='grey20', fg='white', width=200, height=90).pack(pady=10, padx=10)


    def open_file(name):
        if name != '':
            text.delete('1.0', END)
            try:
                name = 'MikuOC/files/'+name
                with open(name, 'r', encoding='utf-8') as f:
                    a = f.read()
                    text.insert(END, a)
            except FileNotFoundError:
                with open(name, 'w', encoding='utf-8') as f:
                    pass
        else:
            Alert()


    def save(x):
        try:
            if name.get() != '':
                a = 'MikuOC/files/'+name.get()
                with open(a, 'w', encoding='utf-8') as f:
                    f.write(x)
            else:
                Alert()
        except FileNotFoundError:
            open_file(a)

    text = Text(window, bg= 'grey20', fg='white')
    text.pack(side= 'top', fill= 'x', pady=10, padx=10)

    panel = Frame(window, bg= 'grey30')
    panel.pack(side= 'top', fill= 'both', expand= True)

    name = Entry(panel, bg= 'grey20', fg='white', width=30)
    name.pack(side= 'left', fill= 'x', pady=10, padx=10)

    btns = [
        ('open', lambda : open_file(name.get())),
        ('save', lambda : save(text.get('1.0', END))),
    ]

    for txt, command in btns:
        Button(panel, text= txt, width= 10, bg= 'grey20', fg= 'white', command= command).pack(side= 'left', fill= 'x', pady=10, padx=10)
