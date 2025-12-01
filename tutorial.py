import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title('Variables')
root.geometry('300x200')

# variable_value=tk.StringVar()

variable_value=tk.StringVar(value='Welcome')


label = ttk.Label(root, textvariable=variable_value)
label.pack()

entry = ttk.Entry(root, textvariable=variable_value)
entry.pack()

button = ttk.Button(root, text="Click ME", command=lambda:print(variable_value.get()))
button.pack()

root.mainloop()

#Me vidhiyata String Variables, Intiger Variables, Double, boolean menna me data types valata adhalava 
#Variables create krnn plvn      