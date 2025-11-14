from py5canvas import *
def setup():
    global spacing
    spacing = 5
    x = 0
    create_canvas(600,600)
    background(255)

def draw():
    with push_matrix():#with push_matrix python will automatally call pop_Matrix for you
       stroke_weight(1)
       translate(width/2,height/2)
       rotate(radians(45))
       line_sequence(-width,width,5,height)
    with push_matrix():
        stroke_weight(1)
        translate(width/2,height/2)
        rotate(radians(42))
        line_sequence(-width,width,5,height)

   

def line_sequence(x0,x1,spacing,height) :
    x = x0
    while x < x1:
        line(x,-height,x,height)
        x += spacing 
run()