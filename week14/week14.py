# Exercise 1
# with open("studentdata.txt", "r") as f:
#     for line in f:
#         parts = line.split()
#         if len(parts) == 0:
#             continue
#         name = parts[0]
#         grades = [int(x) for x in parts[1:]]
#         average = sum(grades) / len(grades)
#         print(name, "average:", round(average, 2))


# Exercise 2
# with open("studentdata.txt", "r") as f:
#     for line in f:
#         parts = line.split()
#         if len(parts) == 0:
#             continue
#         name = parts[0]
#         grades = [int(x) for x in parts[1:]]
#         print(name, "min:", min(grades), "max:", max(grades))


# Exercise 3
# import turtle

# t = turtle.Turtle()
# t.speed(0)
# screen = turtle.Screen()

# with open("mystery.txt", "r") as f:
#     for line in f:
#         line = line.strip()
#         if line == "":
#             continue
#         if line == "UP":
#             t.penup()
#         elif line == "DOWN":
#             t.pendown()
#         else:
#             x, y = line.split()
#             t.goto(int(x), int(y))

# t.hideturtle()
# screen.exitonclick()


# Exercise 4
# with open("numbers.txt", "w") as f:
#     for i in range(5):
#         num = input("Enter number " + str(i + 1) + ": ")
#         f.write(num + "\n")

# total = 0
# with open("numbers.txt", "r") as f:
#     for line in f:
#         total += float(line)

# print("Sum:", total)


# Exercise 5
# count = 0
# with open("python_text.txt", "r") as f:
#     for line in f:
#         for word in line.split():
#             word = word.strip(".,!?()\"'")
#             if word == "Python":
#                 count += 1

# print('"Python" appears', count, "times")


# Exercise 6
# names = []
# with open("students.txt", "r") as f:
#     for line in f:
#         name = line.strip()
#         if name != "":
#             names.append(name)

# names.sort()

# with open("sorted_students.txt", "w") as f:
#     for name in names:
#         f.write(name + "\n")

# print("Sorted names:", names)


# Exercise 7
# def remove_blank_lines(source, destination):
#     with open(source, "r") as src, open(destination, "w") as dst:
#         for line in src:
#             if line.strip() != "":
#                 dst.write(line)


# remove_blank_lines("messy.txt", "clean.txt")

# with open("clean.txt", "r") as f:
#     print(f.read())


# Exercise 8
def filter_even(filename):
    with open(filename, "r") as f:
        for line in f:
            for x in line.split():
                num = int(x)
                if num % 2 == 0:
                    print(num)


filter_even("values.txt")
