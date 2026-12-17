from tkinter import *

def tt_root(root):
    ttr = Toplevel(root)
    ttr.title('крестики нолики')
    ttr.resizable(width=False, height=False)
    ttr['bg'] = 'grey20'
    ttr.transient(root)
    root.update_idletasks()
    x = root.winfo_x() + 50
    y = root.winfo_y() + 100
    ttr.geometry(f"+{x}+{y}")
    p = 'X'; b = [' '] * 9; buttons = []

    def cl(i):
        nonlocal  p, b
        if b[i-1] == ' ':
            b[i-1] = p
            buttons[i-1].config(text=p)
        else:
            return
        win_list = [
                [0, 1, 2], [3, 4, 5], [6, 7, 8],
                [0, 3, 6], [1, 4, 7], [2, 5, 8],
                [0, 4, 8], [2, 4, 6]
            ]
        for combo in win_list:
            if b[combo[0]] == b[combo[1]] == b[combo[2]] != ' ':
                lb.config(text = f'{p} win')
                p = ' '
                for btn in buttons:
                    btn.config(state='disabled')
                return
        if ' ' not in b:
            lb.config(text = f'draw')
            for btn in buttons:
                btn.config(state='disabled')
            return
        else:
            p = 'O' if p == 'X' else 'X'
            lb.config(text=f'P: {p}')
        return
    x = 0
    for row in range(3):
        for col in range(3):
            x += 1
            btn = Button(ttr, text=' ', command= lambda i = x: cl(i), background='grey10', foreground='white', activebackground='black', width=10, height=5)
            btn.grid(row=row+1, column=col)
            buttons.append(btn)
    lb = Label(ttr, text=f'P: {p}', background='grey10', foreground='white', width= 30)
    lb.grid(row=0, column=0, columnspan=3)
