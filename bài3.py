import turtle

# Thiết lập cửa sổ
window = turtle.Screen()
window.bgcolor("white")

painter = turtle.Turtle()
painter.pensize(3)

colors = ["red", "green", "blue"]

# Vẽ 12 vòng tròn xoay quanh tâm
for i in range(12):
    painter.pencolor(colors[i % 3])  # lặp 3 màu: đỏ – xanh lá – xanh dương
    painter.circle(100)
    painter.left(30)  # xoay 30 độ để vẽ vòng tròn tiếp theo

painter.hideturtle()
window.mainloop()
