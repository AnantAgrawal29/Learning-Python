import tkinter as tk

def press(key):
    entry.insert(tk.END, key)

def clear():
    entry.delete(0, tk.END)

def calculate():
    try:
        result = eval(entry.get())
        clear()
        entry.insert(0, result)
    except Exception:
        clear()
        entry.insert(0, "Error")

root = tk.Tk()
root.title("Calculator")
root.config(bg="black")
root.geometry("400x500")
root.resizable(False, False)

entry = tk.Entry(root, font=("Arial", 20))
entry.pack(fill="x", padx=10, pady=30)

buttons = [
    '1','2','3',
    '4','5','6',
    '7','8','9',
    '0','+','-',
    '*','/','=','Clear'
]

frame = tk.Frame(root)
frame.config(bg="black")
frame.pack()

row = 0
col = 0

for b in buttons:
    if b == '=':
        tk.Button(frame, fg="white", bg="purple",text=b, width=16, height=2, command=calculate).grid(row=row, column=col, padx=2, pady=1)
    elif b=='Clear':
        tk.Button(frame, fg="white",bg="purple",text="Clear", width=16, height=2, command=clear).grid(row=row, column=col, padx=2, pady=1)
    else:
        if b=='0':
            tk.Button(frame, fg="white",bg="purple",text=b, width=16, height=2, command=lambda x=b: press(x)).grid(row=row, column=1,padx=2, pady=1)
            row+=1
            col+=2
        else:
            tk.Button(frame, fg="white",bg="purple", text=b, width=16, height=2, command=lambda x=b: press(x)).grid(row=row, column=col,padx=2, pady=1)

    col += 1
    if col > 2:
        col = 0
        row += 1

root.mainloop()
