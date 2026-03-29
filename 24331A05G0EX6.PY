import tkinter as tk
root = tk.Tk()
root.title("Geometry Demo")
tk.Label(root, text="pack()", bg="lightblue").pack(fill="x")
tk.Label(root, text="grid(0,0)", bg="lightgreen").grid(row=0, column=0)
tk.Label(root, text="grid(0,1)", bg="lightgreen").grid(row=0, column=1)
tk.Label(root, text="place(50,50)", bg="yellow").place(x=50, y=50)
root.geometry("300x150")
root.mainloop()
