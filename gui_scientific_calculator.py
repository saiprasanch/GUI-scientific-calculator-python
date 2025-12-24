import tkinter as tk
import math

def click(value):
    entry.insert(tk.END, value)

def clear():
    entry.delete(0, tk.END)

def calculate():
    try:
        expression = entry.get()
        result = eval(expression)
        clear()
        entry.insert(tk.END, result)
    except:
        clear()
        entry.insert(tk.END, "Error")

def sin():
    value = math.sin(math.radians(float(entry.get())))
    clear()
    entry.insert(tk.END, value)

def cos():
    value = math.cos(math.radians(float(entry.get())))
    clear()
    entry.insert(tk.END, value)

def tan():
    value = math.tan(math.radians(float(entry.get())))
    clear()
    entry.insert(tk.END, value)

def sqrt():
    value = math.sqrt(float(entry.get()))
    clear()
    entry.insert(tk.END, value)

root = tk.Tk()
root.title("Scientific Calculator")
root.geometry("360x450")

entry = tk.Entry(root, font=("Arial", 18), justify="right")
entry.pack(fill=tk.BOTH, padx=10, pady=10)

buttons = [
    "7","8","9","/",
    "4","5","6","*",
    "1","2","3","-",
    "0",".","+","=",
]

frame = tk.Frame(root)
frame.pack()

row = col = 0
for b in buttons:
    if b == "=":
        cmd = calculate
    else:
        cmd = lambda x=b: click(x)

    tk.Button(frame, text=b, width=8, height=2, command=cmd)\
        .grid(row=row, column=col, padx=2, pady=2)

    col += 1
    if col == 4:
        col = 0
        row += 1

extra = tk.Frame(root)
extra.pack(pady=5)

tk.Button(extra, text="sin", width=8, command=sin).grid(row=0, column=0)
tk.Button(extra, text="cos", width=8, command=cos).grid(row=0, column=1)
tk.Button(extra, text="tan", width=8, command=tan).grid(row=0, column=2)
tk.Button(extra, text="√", width=8, command=sqrt).grid(row=0, column=3)
tk.Button(extra, text="C", width=35, command=clear).grid(row=1, column=0, columnspan=4)

root.mainloop()
