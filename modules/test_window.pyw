import webbrowser
from sympy import *
from tkinter import *

def Calc(root):
    win = Toplevel(root)
    win.transient(root)
    win.resizable(width=False, height=False)
    win.title('v5')
    win['bg'] = 'grey20'
    root.update_idletasks()
    x = root.winfo_x() + 50
    y = root.winfo_y() + 100
    win.geometry(f'+{x}+{y}')
    value = ''
    history = []

    def my_log(base, num):
        return log(num, base)

    def my_sin(deg):
        return sin(deg * pi / 180)

    def my_cos(deg):
        return cos(deg * pi / 180)

    def my_tan(deg):
        return tan(deg * pi / 180)

    def error(a):
        with open('MikuOC/log', 'a', encoding='utf-8') as file:
            file.write('\n' + str(a))

    def clear_his(hrt):
        with open('MikuOC/his_5', 'w', encoding='utf-8') as file:
            pass
        hrt.destroy()

    def his():
        with open('MikuOC/his_5', 'r', encoding='utf-8') as file:
            a = file.read()
        his_root = Toplevel(win)
        his_root.transient(root)
        win.update_idletasks()
        x = root.winfo_x() + 100
        y = root.winfo_y() + 150
        his_root.geometry(f'200x400+{x}+{y}')
        his_root.resizable(width=False, height=False)
        his_root['bg'] = 'grey20'
        his_root.title('h')

        h_txt = Text(his_root, bg='grey', fg='black', bd=0, wrap='word', font=('Consolas', 8))
        h_txt.pack(fill='both', expand=True, padx=10, pady=(10, 50))

        h_txt.insert('1.0', a)
        h_txt.config(state='disabled')

        clear = Button(his_root, text='РћС‡РёСЃС‚РёС‚СЊ РёСЃС‚РѕСЂРёСЋ', command=lambda: clear_his(his_root))
        clear.place(x=0, y=360)

    def rec():
        try:
            with open('MikuOC/his_5', 'a', encoding='utf-8') as file:
                for i in history:
                    file.write('=============' + '\n' + i + '\n')
            history.clear()
        except Exception as e:
            error(e)

    def click(v):
        nonlocal value
        if value == 'Hello World':
            value = ''
        f = ('в€љ(', '!(', '(', 'X', 'sin(', 'cos(', 'tg(', 'ПЂ', 'log(')
        fn = '0123456789'
        ret = [
            v == ')' and value and value[-1] in '+-*/^.,',
            v == '=' and value.count('=') == 1,
            not value and v in '+*/^=).,',
            v == ')' and value.count('(') <= value.count(')')
        ]
        ret2 = [
            value and v in fn and value[-1] in 'X)',
            v in f and value and value[-1] not in '+-*/^(=.,'
        ]
        if v == '.':
            if value and value[-1] not in '1234567890':
                return
            for i in reversed(value):
                if i == '.':
                    return
                if i in '+-*/^()=':
                    break
        if any(ret2):
            value += '*'
        if any(ret):
            return
        if v in '+-*/^=,' and value and value[-1] in '+-*/^,':
            value = value[:-1]
        if v == '=':
            while value.count('(') > value.count(')'):
                value += ')'
        value += v
        lb.config(text=value)

    def delete():
        nonlocal value
        Delete = ['в€љ(', '!(', 'sin(', 'cos(', 'tg(', 'log(']
        for i in Delete:
            if value.endswith(i):
                value = value[:-len(i)]
                lb.config(text=value)
                return
        else:
            value = value[:-1]
            lb.config(text=value)

    def clear():
        nonlocal value
        value = ''
        lb.config(text=value)

    def eq(V):
        k = ''
        if 'X' not in V:
            lb.config(text='РҐ РЅРµС‚')
            return
        if V == 'X=X':
            lb.config(text='X = X')
            return
        x = symbols('X')
        d = {
            'X': x,
            'sqrt': sqrt,
            'factorial': factorial,
            'log': my_log,
            'sin': my_sin,
            'cos': my_cos,
            'tg': my_tan,
            'pi': pi
        }
        try:
            r, l = V.split('=')
            Na = sympify(r, locals=d)
            Nb = sympify(l, locals=d)
            try:
                X = solve(Eq(Na, Nb), x)
            except NotImplementedError:
                X = []
                for n in range(-100, 101):
                    a = Na.subs(x, n)
                    b = Nb.subs(x, n)
                    if a == b:
                        X.append(Integer(n))
        except Exception as e:
            error(e)
            lb.config(text='РћС€РёР±РєР°')
            return

        for i in X:
            if i.is_real:
                i = round(float(i.evalf()), 4)
                if i == int(i):
                    i = int(i)
                k += f'{i}; '
        if k.endswith('; '):
            k = k[:-2]
        if k:
            lb.config(text=f'X = {k}')
        else:
            k = 'not'
            lb.config(text=f'X = (?)')
        history.append(f'{value}\nX = {k}')
        rec()

    def calc(V):
        d = {
            'sqrt': sqrt,
            'factorial': factorial,
            'log': my_log,
            'sin': my_sin,
            'cos': my_cos,
            'tg': my_tan,
            'pi': pi
        }
        nonlocal value
        try:
            V = round(float(sympify(V, locals=d).evalf()), 2)
            if V == int(V):
                V = int(V)
        except Exception as e:
            error(e)
        V = f'{V:,}'
        lb.config(text=f'{value} \n= {V}')
        history.append(f'{value} = {V}')
        rec()

    def result():
        nonlocal value
        try:
            if value == '67':
                webbrowser.open('https://www.youtube.com/watch?v=dQw4w9WgXcQ&pp=ygUO0YDQuNC60YDQvtC70Ls%3D')
            if value[-1] in '+-/*^':
                value = value[:-1]
            if value[-1] == '=':
                value = value[:-1]
            while value.count('(') > value.count(')'):
                value += ')'
            V = value
            dict = {
                'в€љ(': 'sqrt(',
                '!(': 'factorial(',
                '^': '**',
                'ПЂ': 'pi'
            }
            for old, new in dict.items():
                V = V.replace(old, new)
            if '=' in V:
                eq(V)
            else:
                calc(V)
        except Exception as e:
            error(e)

    def key_input(event):
        char = event.char
        keysym = event.keysym
        if char in '0123456789+-*/^().=':
            click(char)
        elif char == ',':
            click('.')
        elif char in 'xXС…РҐ':
            click('X')
        elif char == '!':
            click('!(')
        elif char in 'sSС‹Р«':
            click('в€љ(')
        elif keysym == 'Return':
            result()
        elif keysym == 'BackSpace':
            delete()
        elif keysym in ('Escape', 'Delete'):
            clear()

    def info():
        a = '''
    РЎРїСЂР°РІРєР°:
        1. "," Рё "." СЌС‚Рѕ РєРЅРѕРїРєРё РґР»СЏ СЂР°Р·РЅС‹С… Р·Р°РґР°С‡. "." РґР»СЏ РґСЂРѕР±РЅС‹С… С‡РёСЃРµР», Р° "," РґР»СЏ Р»РѕРіР°СЂРёС„РјРѕРІ
    
        2. Р”Р»СЏ Р»РѕРіР°СЂРёС„РјРѕРІ:
             log(РѕСЃРЅРѕРІР°РЅРёРµ, С‡РёСЃР»Рѕ)
    
        3. sin, cos Рё tg СЃС‡РёС‚Р°СЋС‚ СѓРіР»С‹ РІ РіСЂР°РґСѓСЃР°С… (РЅР°РїСЂРёРјРµСЂ, sin(30) = 0.5)
    
    Р§С‚Рѕ РЅРѕРІРѕРіРѕ:
            РЅРёС‡РµРіРѕ
            
    Р’РІРѕРґ СЃ РєР»Р°РІРёР°С‚СѓСЂС‹:
        Р”Р»СЏ РїРѕР»СѓС‡РµРЅРёСЏ СЂРµР·СѓР»СЊС‚Р°С‚Р° вЂ” Enter
        "=" вЂ” "="
        "+" вЂ” Shift + "="
        "-" вЂ” "-"
        "*" вЂ” Shift + "8"
        "/" вЂ” Shift + "\" РїСЂРё СЂСѓСЃСЃРєРѕР№ СЂР°СЃРєР»Р°РґРєРµ. "." / "/" РїСЂРё Р°РЅРіР»РёР№СЃРєРѕР№
        "^" вЂ” Shift + 6 РЅР° Р°РЅРіР» СЂР°СЃРєР»Р°РґРєРµ
        "!" вЂ” Shift + "1"
        "в€љ" вЂ” Р«/S 
        "." вЂ” РЅР° СЂСѓСЃСЃРєРѕР№ СЂР°СЃРєР»Р°РґРєРµ ".", "СЋ" РЅР° Р°РЅРіР»РёР№СЃРєРѕР№
        "(", ")" вЂ” Shift + 9/0
        "X" вЂ” X/x РЅР° Р°РЅРіР» РёР»Рё РҐ/С… РЅР° СЂСѓСЃ
        "вЊ«" вЂ” backspace/ <вЂ”
        "C" вЂ” Esc/Delete
        Р§С‚РѕР±С‹ РІРІРµСЃС‚Рё РєРѕСЂРµРЅСЊ РЅР°Р¶РјРёС‚Рµ S(En)/Р«(Р Сѓ)
    '''
        info_root = Toplevel(win)
        info_root.transient(root)
        win.update_idletasks()
        x = root.winfo_x() + 100
        y = root.winfo_y() + 150
        info_root.geometry(f'500x400+{x}+{y}')
        info_root.resizable(width=False, height=False)
        info_root['bg'] = 'grey20'
        info_root.title('info')

        i_txt = Text(info_root, bg='grey', fg='black', bd=0, wrap='word', font=('Consolas', 8))
        i_txt.pack(fill='both', expand=True, padx=10, pady=(10, 10))

        i_txt.insert('1.0', a)
        i_txt.config(state='disabled')

    buttons = []
    TF = False
    def more():
        nonlocal TF, buttons
        if not TF:
            for b in buttons:
                b.grid()
            TF = True
        else:
            for b in buttons:
                b.grid_remove()
            TF = False

    abg = 'grey12'; fg = 'white'; fg_n = 'black'; bg = 'grey30'; weidth = 4; height = 1; O = 3
    bt = [
        ('C', clear, 1, 2, 1, 'red'),
        ('his', his, 6, 0, 2, fg_n),
        ('вЊ«', delete, 1, 0, 2, 'red'),
        ('=', result, 6, 2, 2, 'orange'),
        ('i', info, 1, 3, 1, 'red'),
        ('m', more, 5, 2, 1, 'white')
    ]
    button = [
        ('7', '7', 2, 0, 1, fg_n), ('8', '8', 2, 1, 1, fg_n), ('9', '9', 2, 2, 1, fg_n), ('/', '/', 2, 3, 1, fg),
        ('4', '4', 3, 0, 1, fg_n), ('5', '5', 3, 1, 1, fg_n), ('6', '6', 3, 2, 1, fg_n), ('*', '*', 3, 3, 1, fg),
        ('1', '1', 4, 0, 1, fg_n), ('2', '2', 4, 1, 1, fg_n), ('3', '3', 4, 2, 1, fg_n), ('-', '-', 4, 3, 1, fg),
        ('0', '0', 5, 1, 1, fg_n), ('+', '+', 5, 3, 1, fg), ('.', '.', 5, 0, 1, fg)
    ]
    button_2 = [
        ('(', '(', 0, 4, 1, fg), (')', ')', 0, 5, 1, fg), ('в€љ', 'в€љ(', 1, 5, 1, fg),
        ('!', '!(', 1, 4, 1, fg), ('ПЂ', 'ПЂ', 2, 4, 1, fg), ('^', '^', 3, 4, 1, fg),
        ('log', 'log(', 6, 4, 1, fg), (',', ',', 6, 5, 1, fg), ('sin', 'sin(', 2, 5, 1, fg),
        ('cos', 'cos(', 3, 5, 1, fg), ('tg', 'tg(', 4, 5, 1, fg),
        ('X', 'X', 5, 4, 1, fg), ('=', '=', 5, 5, 1, fg), ('HW', 'Hello World', 4, 4, 1, fg)
    ]

    for text, val, row, col, span, color in bt:
        Button(win, text=text, command=val, width=weidth, height=height, background=bg, activebackground=abg,
               foreground=color, font=("Consolas", 11, "bold"), relief="flat").grid(row=row, column=col, sticky="nsew", columnspan=span, padx=O, pady=O)
    for text, val, row, col, span, color in button:
        Button(win, text=text, command=lambda v=val: click(v), width=weidth, height=height, background=bg,
               activebackground=abg, foreground=color, font=("Consolas", 11, "bold"), relief="flat").grid(row=row, column=col, sticky="nsew", columnspan=span, padx=O, pady=O)
    for text, val, row, col, span, color in button_2:
        btn = Button(win, text=text, command=lambda v=val: click(v), width=weidth, height=height, background=bg, activebackground=abg,
                     foreground=color, font=("Consolas", 11, "bold"), relief="flat")
        btn.grid(row=row, column=col, sticky="nsew", columnspan=span, padx=O, pady=O)
        btn.grid_remove()
        buttons.append(btn)
    lb = Label(win, text='', width=9, height=3, background='grey10', foreground='white')
    lb.grid(row=0, column=0, sticky="nsew", columnspan=4)
    win.bind('<Key>', key_input)
