from py5canvas import *
num_cols = 10# this is the variable
num_rows = 10 
tile_size_x = 80
tile_size_y = 80

def setup():
    create_canvas(num_cols*tile_size_x, num_rows*tile_size_y)# tile is a square grid, each small grid is tile

def draw():
    background(240)
    fill(0)
    for i in range(num_rows):
        for j in range (num_cols):
            loc_x = tile_size_x * j
            loc_y = tile_size_y * i
            
            # Drawing code
            push_matrix()
            if j % 2 == 0 : # condition 1
                fill(255,0,0)
            elif i % 2 == 0 :# condition 2
                fill(0)

            else  :
                fill(0,255,0)
            # elif:
            #     fill(0)

              
            translate(loc_x, loc_y) # Modify this later
            triangle(tile_size_x/2,0,0,tile_size_y,tile_size_x,tile_size_y)
            pop_matrix()
            '''''
            a = "amin"

            if a == "daniel":
                print("hello daniel")
            elif a == "amin":
                print("hello amin")
            else:
                print("i dont know your name")

            '''
    

            
        
run()
