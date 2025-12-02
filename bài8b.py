import tkinter as tk
from tkinter import messagebox

def show_selected():
    messagebox.showinfo("Selected", f"Bạn chọn: {selected.get()}")

root = tk.Tk()
root.title("Welcome")

selected = tk.IntVar()
selected.set(1)   # mặc định chọn "First"

tk.Radiobutton(root, text="First", variable=selected, value=1).pack(side="left")
tk.Radiobutton(root, text="Second", variable=selected, value=2).pack(side="left")
tk.Radiobutton(root, text="Third", variable=selected, value=3).pack(side="left")

tk.Button(root, text="Click Me", command=show_selected).pack(side="left", padx=10)

root.mainloop()
