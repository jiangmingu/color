from math import cos, sin, pi

t = 0.0
T_MAX = 2 * pi

def setup():
    size(800, 800)
    frame_rate(60)

def draw():
    global t
    background(255)
    translate(width/2, height/2)
    scale(150)

    # 画出完整曲线（可选）
    no_fill()
    stroke(200)
    begin_shape()
    a = 0
    step = 0.01
    while a <= T_MAX:
        r = 2 * cos(4 * a)
        x = r * cos(a)
        y = r * sin(a)
        vertex(x, y)
        a += step
    end_shape()

    # 当前运动的小点（注意：这里只用到一个 t，是标量）
    r = 2 * cos(4 * t)
    x = r * cos(t)
    y = r * sin(t)

    no_stroke()
    fill(255, 0, 0)
    circle(x, y, 0.08)

    # 更新 t
    t += 0.02
    if t > T_MAX:
        t = 0.0
