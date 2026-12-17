from tkinter import *
def task_manager(root):
    task_root = Toplevel(root)
    task_root.title('Диспетчер задач')
    task_root.resizable(False, False)
    task_root['bg'] = 'grey30'
    task_root.transient(root)
    root.update_idletasks()
    x = root.winfo_x() + 50
    y = root.winfo_y() + 100
    task_root.geometry(f'300x400+{x}+{y}')

    task_list = Text(task_root, bg= 'grey10', fg= 'white')
    task_list.pack(fill= 'both', padx= 10, pady= 10)
    task_list.config(state='disabled')

    def task():
        try:
            a = []
            for item in root.winfo_children():
               if isinstance(item, Toplevel):
                   a.append(item.title())
                   task_list.config(state='normal')
                   task_list.delete('1.0', END)
                   task_list.insert('1.0', '\n'.join(a))
                   task_list.config(state='disabled')
            root.after(500, task)
        except Exception:
            pass
    task()