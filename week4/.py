from py5canvas import *
array = []

def setup():
    create_canvas(600,600)
    background(225)
   
    no_fill()
    
    stroke_weight(0.9)
    text_align(CENTER)
    text(f"({mouse_x:.0f}, {mouse_y:.0f})", width-10, 10) 
    

def draw():

    background(225)
    translate(width/2, height/2)

    grid_X = 120               # 取样更多 → 更密（原来 60）
    A = min(width, height) * 0.42
    move_X = remap(mouse_x, 0, width, 0, 0.7)
    move_Y = remap(mouse_y, 0, height, 0, 0.7)

    for i in range(grid_X):
       
        t = TWO_PI * i / (grid_X - 1)           
        X = cos(10*t + frame_count * 0.06*move_X) * A
        Y = sin(10*t + frame_count * 0.05*move_Y) * A  

        EX = cos(5*t + frame_count * 0.02*move_X) * A
        EY = sin(5*t + frame_count * 0.01*move_Y) * A  

        SX = cos(2*t + frame_count * 0.08*move_X) * A
        SY = sin(3*t + frame_count * 0.08*move_Y) * A  
        rect(X, Y, 20,20,1)   
        ellipse(EY,EX, 20,10)
        star(SX,SY)
        


def star(X,Y):
    #fill(0)
    color= remap(mouse_y, 0, height, 20,255)
    color_X = remap(mouse_x, 0,width,200,255)
    stroke(color, 0, color_X)
    ellipse(X,Y,20,1)
    ellipse(X,Y,1,20)
         




  
def key_pressed():
    if key_pressed in ('d', 'D'):
       
        save_image(f"output/frame-{frame_count:05d}.png")
        print("Saved!")
        
   
run()
