from tkinter import *
import time
import modules.test_window as window
import modules.v5 as calc
import modules.TT_V2 as tt
import modules.minesweeper as ms
import modules.task_manager as tm

root = Tk()
root.geometry("1100x700+350+100")
root.title("MikuOC")
root.resizable(0, 0)
root['bg'] = '#1e2a38'

panel = Frame(root, bg='#16213e', height=50)
panel.pack(side=BOTTOM, fill=X)
panel.pack_propagate(0)

btn = [
    ('крестики \nнолики', tt.tt_root),
    ('блокнот', window.open_window),
    ('сапер', ms.ms),
    ('калькулятор', calc.Calc),
    ('Диспетчер \nзадач', tm.task_manager)
]
for text, comm in btn:
    Button(panel, text=text, bg='#0f3460', width=9, height=7, command= lambda c= comm: c(root), font=("Consolas", 8, "bold")).pack(side=LEFT, pady=5, padx=5)

Button(panel,text='OFF' ,bg= 'red', width=5, height=5, command= lambda: root.destroy()).pack(side=RIGHT, pady=5, padx=5)
clock_label = Label(
    panel,
    font=("Consolas", 11, "bold"),
    bg='#16213e',
    fg='white'
)
clock_label.pack(side=RIGHT, padx=15)

def update_clock():
    current_time = time.strftime("%H:%M:%S\n%d.%m.%Y")
    clock_label.config(text=current_time)
    root.after(1000, update_clock)

update_clock()
root.mainloop()