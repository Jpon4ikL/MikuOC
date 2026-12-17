from tkinter import *
import random

def ms(root):
    win = Toplevel(root)
    win.transient(root)
    win.resizable(width=False, height=False)
    win['bg'] = 'grey20'
    win.title('ms')

    root.update_idletasks()
    x = root.winfo_x() + 50
    y = root.winfo_y() + 100
    win.geometry(f"+{x}+{y}")
    mine = [[0 for _ in range(10)] for _ in range(10)]
    placed = 0
    def cl(r, c):
        if buttons[r][c]['text'] in ('🚩', '❓'):
            return
        count = 0
        for R in [-1, 0, 1]:
            for C in [-1, 0, 1]:
                nr, nc = r + R, c + C
                if 0 <= nr < 10 and 0 <= nc < 10:
                    if mine[nr][nc] == '*':
                        count += 1
        if mine[r][c] == '*':
            buttons[r][c].config(text='*', bg='red')
            for row in buttons:
                for btn in row:
                    btn.config(state='disabled')
            for r in range(10):
                for c in range(10):
                    if mine[r][c] == '*':
                        buttons[r][c].config(text='*', bg='red')
        else:
            buttons[r][c].config(text=str(count))

    def flag(r, c, event):
        if buttons[r][c]['state'] != 'disabled':
            if buttons[r][c]['text'] == '':
                buttons[r][c].config(text='🚩')
            elif buttons[r][c]['text'] == '🚩':
                buttons[r][c].config(text='?')
            elif buttons[r][c]['text'] == '?':
                buttons[r][c].config(text='')
    buttons = []
    for r in range(10):
        row = []
        for c in range(10):
            btn = Button(win,text='', command= lambda r=r, c=c: cl(r, c),width=3, background='grey20', foreground='white')
            btn.grid(row=r, column=c)
            btn.bind('<Button-3>', lambda event, r=r, c=c: flag(r, c, event))
            row.append(btn)
        buttons.append(row)
    while placed < 15:
        r = random.randint(0, 9)
        c = random.randint(0, 9)
        if mine[r][c] != '*':
            mine[r][c] = '*'
            placed += 1