from py5canvas import *
import os
array = []


def setup():
    create_canvas(600,600)
    background(225)
   
    no_fill()
    
    stroke_weight(0.9)
     
    os.makedirs("save", exist_ok=True) 
    

def draw():
     
    background(225)
   
    
    text_align(RIGHT)
    text(f"({mouse_x:.0f}, {mouse_y:.0f})", 75,20)
    rect_mode(CENTER)
    widthR=width-10
    heightR = height-10
    rect(width/2,height/2,widthR,heightR)
    
    grid_X = 120               
    A = min(width, height) * 0.42
    move_X = remap(mouse_x, 0, width, 0, 0.7)
    move_Y = remap(mouse_y, 0, height, 0, 0.7)
    #angle = frame_count * 0.06 * move_X   
    #turns = angle / (2*PI) 
    #text_align(RIGHT)
    #text(f"{turns:.2f} turns", 100, 40) 
    stroke(0,240,234)
 
    translate(width/2, height/2)

   
    
    for i in range(grid_X):
       
        t = TWO_PI * i / (grid_X - 1)           
        X = cos(10*t + frame_count * 0.06*move_X) * A
        Y = sin(10*t + frame_count * 0.05*move_Y) * A  

        EX = cos(15*t + frame_count * 0.01*move_X) * A
        EY = sin(15*t + frame_count * 0.01*move_Y) * A  

        SX = cos(1*t + frame_count * 0.09*move_X) * A
        SY = sin(1*t + frame_count * 0.08*move_Y) * A  
        rect(X, Y, 20,20,1)   
        ellipse(EY,EX, 4,4)
        star(SX,SY)
        drawLine(X,Y)
        drawLine(EX,EY)
        


def star(X,Y):
    #fill(0)
    color= remap(mouse_y, 0, height, 20,225)
    color_X = remap(mouse_x, 0,width,170,225)
    stroke(60, color, color_X)
    ellipse(X,Y,20,1)
    ellipse(X,Y,1,20)
def drawLine(x,y):
     
     
     line(0,4,x,y)
    


         




  
def mouse_pressed():
  
       
        save(f"output/frame-{frame_count:05d}.png")
        print("Saved!")
        
   
run()
