from py5canvas import *

num_rows = 20
num_cols = 20

def setup():
    create_canvas(600, 600)
    global tile_width, tile_height
    tile_width = width / num_cols
    tile_height = height / num_rows
    
def draw():
    random_seed(232)
    
    print(random(100))
    background(255)
    for i in range(num_rows):
        for j in range(num_cols):
            push_matrix()
            translate(tile_width * j, tile_height * i)
            draw_tile(i, j, tile_width, tile_height)
            pop_matrix()
      
def draw_tile(row, col, cell_width, cell_height):
    choice = random_int(2) 
    scale(0.5)
    circle(0, 0, 20)
    
    if choice == 1:
        line(-cell_width, -cell_height, cell_width, cell_height)
    else:
        line(cell_width, -cell_height, -cell_width, cell_height)

run()