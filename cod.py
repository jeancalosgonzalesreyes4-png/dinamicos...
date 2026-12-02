from turtle import *
import colorsys
import math

speed (0)
bgcolor("black")
hideturtle()

def dibujar_p():
    goto(0, -40)
    for i in range(16):
        for j in range(18):
            c= colorsys.hsv_to_rgb(0.125, 1, 1)
            color(c)
            rt(90)
            circle(100 - j *4, 90)
            lt(90)
            circle(100 - j *4, 90)
            rt(180)
        circle(40, 24)

def dibujar_cen():
    color("black")
    shape("turtle")
    fillcolor("brown")
    phi = 137.508 * (math.pi/ 180.0)
    for i in range(200):
        r=2 * math.sqrt(i)
        theta = i * phi
        x= r * math.cos(theta)
        y= r * math.sin(theta)
        penup()
        goto(x, y)
        setheading(i * 137.508)
        pendown()
        stamp()

def dibujar_t():
            penup()
            goto(0, -40)
            pendown()
            color("green")
            begin_fill()
            setheading(270)
            fd(250)
            lt(90)
            fd(10)
            lt(90)
            fd(250)
            lt(90)
            fd(10)
            end_fill()

def dibujar_c_t():
     penup()
     goto(100, 220)
     color("Black")
     begin_fill()
     for _ in range(2):
          fd(300)
          rt(90)
          fd(50)
          rt(90)
end_fill()
penup()
goto(0, 230)
pendown()
color("white")
write("💛 PARA EL AMOR DE MI VIDA 🌻",
      font=("Arial", 50, "bold"),
      align= "center")

dibujar_c_t()
dibujar_t()
dibujar_cen()
dibujar_p()

done() 
