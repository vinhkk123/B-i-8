from tkinter import *

root = Tk()
root.title("Thông Tin Cá Nhân")

Label(root, text="THÔNG TIN CÁ NHÂN", font=("Arial", 16, "bold")).grid(row=0, column=0, columnspan=2, pady=10)

Label(root, text="Họ và tên:").grid(row=1, column=0, sticky=W, padx=10, pady=5)
Label(root, text="Ngày tháng năm sinh:").grid(row=2, column=0, sticky=W, padx=10, pady=5)
Label(root, text="MSSV:").grid(row=3, column=0, sticky=W, padx=10, pady=5)
Label(root, text="Ngành học:").grid(row=4, column=0, sticky=W, padx=10, pady=5)

Label(root, text="Nguyễn Văn Vinh").grid(row=1, column=1, sticky=W)
Label(root, text="21/05/2006").grid(row=2, column=1, sticky=W)
Label(root, text="245752021610086").grid(row=3, column=1, sticky=W)
Label(root, text="kĩ thuật điều khiển và tự động hoá").grid(row=4, column=1, sticky=W)

root.mainloop()
