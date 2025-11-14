from py5canvas import *
import os
array = []

def setup():
    create_canvas(600,600)
    background(225)
   
    fill(255)
    
    stroke_weight(0.8)
    
    os.makedirs("save", exist_ok=True) 
    

def draw():
    background(225)
    translate(width/2, height/2)

    grid_X = 1200
    R = 200  # 圆半径

    stroke(255, 0, 255)
    no_fill()
    push_matrix()
    for i in range(grid_X):
        if(mouse_x <width/2 and mouse_y< height/2):
            t = TWO_PI * i*0.2/ grid_X
            X = cos(t*frame_count*0.01) * R 
            Y = sin(t*frame_count*0.02) * R 

            SX = sin(t*frame_count*0.01) * R 
            SY = cos(t*frame_count*0.02) * R 

       
            ellipse(X, Y,2,2) 
            color= remap(mouse_y, 0, height, 20,255)
            color_X = remap(mouse_x, 0,width,200,255)
            stroke(0, color, color_X)
            
        elif(mouse_y > height/2 and mouse_x > width/2):
            t = TWO_PI * i*0.7/ grid_X
            SX = sin(t*frame_count*0.4) * R 
            SY = cos(t*frame_count*0.05) * R 
            rect(SX,SY,2,2) 
            color= remap(mouse_y, 0, height, 20,255)
            color_X = remap(mouse_x, 0,width,200,255)
            stroke(color, color_X, color_X)
        elif(mouse_x< width/2 and mouse_y> height/2):

            t = TWO_PI * i*0.4/ grid_X
            HX = sin(t*frame_count*0.05) * R 
            HY = cos(t*frame_count*0.07) * R 
            ellipse(HX, HY,2,2) 
            color= remap(mouse_y, height/2, height, 20,255)
            color_X = remap(mouse_x, 0,width/2,200,255)
            stroke(color, 0, color_X)
       
        
    
             
          
    pop_matrix()


def star(X,Y):
    #fill(0)
    color= remap(mouse_y, 0, height, 20,255)
    color_X = remap(mouse_x, 0,width,200,255)
    stroke(color, 0, color_X)
    ellipse(X,Y,20,1)
    ellipse(X,Y,1,20)
def drawLine(x,y):
     
     
     line(0,4,x,y)
    


         




  
def mouse_pressed():
  
       
        save(f"output/frame-{frame_count:05d}.png")
        print("Saved!")
        
   
run()
