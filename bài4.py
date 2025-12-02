print("Sinh vien: Nguyen van vinh")
print("ma so SV : 245752021610086")


from tkinter import *

# Tạo cửa sổ window form
window = Tk()
window.title("Demo Tkinter")
window.geometry("350x200")

# Tạo nhãn (label)
lbl = Label(window, text="Hello")
lbl.grid(column=0, row=0)

# Hàm xử lý sự kiện khi bấm button
def clicked():
    lbl.configure(text="Button was clicked !!!")

# Tạo button + đổi màu nền (bg) và màu chữ (fg)
btn = Button(window, 
             text="Click Me", 
             command=clicked, 
             bg="lightblue",     # màu nền button
             fg="darkred")       # màu chữ button
btn.grid(column=1, row=0)

# Chạy vòng lặp giao diện
window.mainloop()
