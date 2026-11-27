# #Exercise1
# def fizz_buzz(n):
#     for i in range(1, n + 1):
#         if i % 15 == 0:
#             print("FizzBuzz")
#         elif i % 3 == 0:
#             print("Fizz")
#         elif i % 5 == 0:
#             print("Buzz")
#         else:
#             print(i)
#
# fizz_buzz(16)


# #Exercise2
# def digit_sum(n):
#     total = 0
#     while n > 0:
#         total = total + n % 10
#         n = n // 10
#     return total
#
# print(digit_sum(1234))
# print(digit_sum(0))


# #Exercise3
# def alternate_case(s):
#     result = ""
#     for i in range(len(s)):
#         if i % 2 == 0:
#             result = result + s[i].upper()
#         else:
#             result = result + s[i].lower()
#     return result
#
# print(alternate_case("hello world"))


# #Exercise4
# import turtle
# def draw_polygon(t, sides, length):
#     for i in range(sides):
#         t.forward(length)
#         t.left(360 / sides)
#
# screen = turtle.Screen()
# screen.bgcolor("lightgreen")
#
# t = turtle.Turtle()
# t.speed(0)
# t.pensize(3)
#
# shapes = [("red", 3, -150), ("yellow", 4, -30), ("blue", 5, 90)]
#
# for color, sides, x in shapes:
#     t.penup()
#     t.goto(x, -30)
#     t.setheading(0)
#     t.pendown()
#     t.color(color)
#     draw_polygon(t, sides, 60)
#
# t.hideturtle()
# turtle.done()


# #Exercise5
# import turtle
# def filled_square(t, size, color):
#     t.color("black", color)
#     t.begin_fill()
#     for i in range(4):
#         t.forward(size)
#         t.left(90)
#     t.end_fill()
#
# screen = turtle.Screen()
# screen.bgcolor("lightgreen")
# t = turtle.Turtle()
# t.speed(0)
#
# colors = ["red", "blue", "red", "blue", "red"]
#
# for i in range(5):
#     t.penup()
#     t.goto(-165 + i * 70, -25)
#     t.setheading(0)
#     t.pendown()
#     filled_square(t, 50, colors[i])
#
# t.hideturtle()
# turtle.done()


# #Exercise6
# import turtle
# def draw_square(t, size):
#     for i in range(4):
#         t.forward(size)
#         t.left(90)
#
# screen = turtle.Screen()
# screen.bgcolor("lightgreen")
#
# t = turtle.Turtle()
# t.speed(0)
# t.pensize(2)
#
# for i in range(12):
#     draw_square(t, 80)
#     t.left(30)
#
# t.hideturtle()
# turtle.done()


#Exercise7
import turtle
def draw_square(t, size, filled):
    if filled:
        t.begin_fill()
    for i in range(4):
        t.forward(size)
        t.left(90)
    if filled:
        t.end_fill()

screen = turtle.Screen()
screen.bgcolor("lightgreen")

t = turtle.Turtle()
t.speed(0)
t.color("black", "black")

for row in range(6):
    for col in range(6):
        t.penup()
        t.goto(-120 + col * 40, -120 + row * 40)
        t.setheading(0)
        t.pendown()
        draw_square(t, 40, (row + col) % 2 == 0)

t.hideturtle()
turtle.done()

