from py5canvas import *
import os
array = []

def setup():
    create_canvas(600,600)
    background(225)
   
    no_fill()
    
    stroke_weight(0.9)
    text_align(CENTER)
    text(f"({mouse_x:.0f}, {mouse_y:.0f})", width-10, 10) 
    os.makedirs("save", exist_ok=True) 

def draw():
     gridX = 5
     gridY = 5
     cell_W =  width/gridX 
     cell_H = height/gridY
     
     
     for i in range(5):
          for j in range (5):
               cx = (i +0.5) * cell_W +10
               cy = (j + 0.5) * cell_H +10
              
               push_matrix()
               
               translate(cx,cy)
               drawPattern(2)
               pop_matrix()
               stroke_weight(10)
               line(0,cy,0,cy)
               line(cx,0,cx,0)
               
run()
             
               
               
               
          
        

def drawPattern( r):

   
   

    grid_X = 120               # 取样更多 → 更密（原来 60）
    A = min(width, height) * 0.42
    move_X = remap(mouse_x, 0, width, 0, 0.7)
    move_Y = remap(mouse_y, 0, height, 0, 0.7)
    
    for i in range(grid_X):
       
        t = TWO_PI * i / (grid_X - 1)           
        X = cos(10*t + frame_count * 0.06*move_X) * A
        Y = sin(10*t + frame_count * 0.05*move_Y) * A  

        EX = cos(15*t + frame_count * 0.01*move_X) * A
        EY = sin(15*t + frame_count * 0.01*move_Y) * A  

        SX = cos(1*t + frame_count * 0.09*move_X) * A
        SY = sin(1*t + frame_count * 0.08*move_Y) * A  
        rect(X, Y, 20,20,1)   
        ellipse(EY,EX, r,r)
        star(SX,SY)
        


def star(X,Y):
    #fill(0)
    color= remap(mouse_y, 0, height, 20,255)
    color_X = remap(mouse_x, 0,width,200,255)
    stroke(color, 0, color_X)
    ellipse(X,Y,20,1)
    ellipse(X,Y,1,20)


         




  
def mouse_pressed():
  
       
        save(f"output/frame-{frame_count:05d}.png")
        print("Saved!")
        
   
run()
