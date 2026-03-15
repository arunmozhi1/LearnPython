import colorgram as cg
import turtle as tur
import random
import os

rgb_colors = []
def getcolors(num):
    global rgb_colors
    script_dir = os.path.dirname(os.path.abspath(__file__))
    image_path = os.path.join(script_dir, 'mfa.jpg')

    colors = cg.extract(image_path, 30)
    rgb_colors = []
    for color in colors:
        r = color.rgb.r
        g = color.rgb.g
        b = color.rgb.b
        rgb_colors.append((r, g, b))

def print_dots_line(num, direction, angle):
    t.forward(40)
    for _ in range(num):
        t.dot(20, random.choice(rgb_colors))
        t.setheading(direction)
        t.forward(40)
    t.setheading(angle)
    t.dot(20, random.choice(rgb_colors))
    
t = tur.Turtle()
s = tur.Screen()
t.speed("fastest")
t.hideturtle()
t.penup()
s.colormode(255)
getcolors(30)

dir1 = [0, 90, 180, 270]
dir2 = [180, 270, 0, 90]

for i in range(4):
    t.home()
    for _ in range(10):
        print_dots_line(8, dir1[i], 90)
        print_dots_line(8, dir2[i], 90)


#t.setheading(225)
# t.forward(200)# t.setheading(0)

# num_dots = 20
# for _ in range(num_dots):
#     for _ in range(num_dots):
#         t.dot(20, random.choice(rgb_colors))
#         t.forward(40)
#     t.backward(40 * num_dots)
#     t.right(90)
#     t.forward(40)
#     t.left(90)


s.exitonclick()