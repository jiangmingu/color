from py5canvas import *
import math

num_points = 26
spacing = 7
amount = 13

# 用 points 存每个控制点的位置，避免用名字 line（会和绘图库的 line() 冲突）
points = []

def setup():
    create_canvas(500, 500)
    background(250)
    stroke(0, 100)
    stroke_weight(2)
    no_fill()
    random_seed(10)

    # 初始化一列点：x 在画布左外一点（-spacing），y 等距分布在画布高
    for i in range(num_points):
        # 如果你的环境没有 remap，可以把 remap(i,0,num_points-1,0,height)
        # 换成  i * (height / (num_points - 1))
        y = remap(i, 0, num_points - 1, 0, height)
        points.append([ -spacing, y ])

def draw():
    begin_shape()
    for i in range(num_points):
        # 为每个点计算一个角度（0~2π 均匀分布）
        angle = remap(i, 0, num_points - 1, 0, TWO_PI)

        # 每步前进的距离：基础 spacing + 一点随机量
        step = spacing + random(0, 1) * amount

        # 按角度把点往前推进（x,y 分量分别用 cos/sin）
        points[i][0] += math.cos(angle) * step
        points[i][1] += math.sin(angle) * step

        # curve_vertex 需要传 x,y 数字，不是向量对象
        curve_vertex(points[i][0], points[i][1])
    end_shape()

    # 如果整条曲线已经推进到画布右侧，就停止刷新（可选）
    if max(p[0] for p in points) > width + spacing:
        no_loop()
run()