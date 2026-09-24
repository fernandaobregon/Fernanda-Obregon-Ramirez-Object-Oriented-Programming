import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Python Tkinter Example")
root.geometry("640x480")
root.minsize(320, 240)

label = ttk.Label(root, text="Hello World!")
label.pack(padx=20, pady=20)

root.mainloop()