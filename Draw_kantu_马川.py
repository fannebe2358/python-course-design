from turtle import *

# Set up the screen
setup(600, 600)
title("Kantu Drawing - Machuan")
speed(0)
hideturtle()
  
def my_goto(x, y):
    penup()
    goto(x, y)
    pendown()

def circle_at(x, y, r, color):
    my_goto(x, y - r)
    setheading(0)
    fillcolor(color)
    begin_fill()
    circle(r)
    end_fill()

def thick_line(points, width, color):
    for c, w in (("#1b4d2b", width + 8), (color, width)):
        pencolor(c)
        pensize(w)
        my_goto(*points[0])
        for p in points[1:]:
            goto(*p)

def draw_face():
    # Head
    circle_at(0, 0, 150, "#ffe0bd")
    pencolor("black")
    pensize(3)
    my_goto(0, -150)
    setheading(0)
    circle(150)

    # Eyes
    circle_at(-50, 40, 22, "white")
    circle_at(50, 40, 22, "white")
    circle_at(-50, 40, 10, "black")
    circle_at(50, 40, 10, "black")

    # Eyebrows
    thick_line([(-80, 85), (-40, 95)], 4, "black")
    thick_line([(80, 85), (40, 95)], 4, "black")

    # Nose
    thick_line([(0, 30), (0, -10), (15, -10)], 3, "black")

    # Smile
    my_goto(-50, -60)
    setheading(-60)
    pencolor("black")
    pensize(4)
    circle(60, 120)

    # Ears
    circle_at(-150, 0, 25, "#ffe0bd")
    circle_at(150, 0, 25, "#ffe0bd")

    # Hair
    thick_line([(-140, 80), (-100, 140), (-40, 160)], 10, "#5a3e1b")
    thick_line([(-40, 160), (20, 170), (80, 150)], 10, "#5a3e1b")
    thick_line([(80, 150), (140, 80)], 10, "#5a3e1b")

def main():
    draw_face()
    my_goto(0, -220)
    write("Machuan", align="center", font=("Arial", 16, "bold"))
    done()

if __name__ == "__main__":
    main()
