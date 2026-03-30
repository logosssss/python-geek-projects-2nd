# def factorial(n):
#     if n==1:
#         return 1
#     else:  # pyright: ignore[reportUnreachable]
#         return n*factorial(n-1)


# print(factorial(5))

import math
import turtle

#B = A + d × n
def draw_triangle(x1,y1,x2,y2,x3,y3,t):
    #绘制三角形
    t.up()
    t.setpos(x1,y1)
    t.down()
    t.setpos(x2,y2)
    t.setpos(x3,y3)
    t.setpos(x1,y1)
    t.up()

def main():
    print("testing turtle graphics...")
    t = turtle.Turtle()
    t.hideturtle()
    t.speed(0)  # 尽量快（分形递归会比较慢）

    # draw_triangle(-100,0,0,-173.2,100,0,t)

    # turtle.mainloop()

    # 递归深度：越大越细致（绘制越慢）
    depth = 5

    # 选择要画的分形：'koch' 或 'sierpinski'
    mode = "sierpinski"

    # 等边三角形顶点（用于两种分形）
    A = (-100.0, 0.0)
    B = (100.0, 0.0)
    C = (0.0, 173.2)

    try:
        if mode == "koch":
            # 科赫雪花：三条边分别绘制“柯赫曲线”（CCW：A -> C -> B -> A）
            for (sx, sy), (ex, ey) in [(A, C), (C, B), (B, A)]:
                t.up()
                t.setpos(sx, sy)
                t.down()
                drawKochSF(sx, sy, ex, ey, t, depth=depth)
        elif mode == "sierpinski":
            # 谢尔平斯基三角形
            drawSierpinskiTriangle(A[0], A[1], B[0], B[1], C[0], C[1], t, depth=depth)
        else:
            raise ValueError("mode must be 'koch' or 'sierpinski'")
    except Exception as e:
        print(e)
    finally:
        turtle.mainloop()

def drawKochSF(x1, y1, x2, y2, t, depth: int = 4):
    """
    从 (x1,y1) 到 (x2,y2) 递归绘制一段 Koch 曲线。
    - depth==0：画直线段
    - depth>0：三等分 + 顶点（等边三角形）+ 四段递归
    """
    dx = x2 - x1
    dy = y2 - y1
    d = math.hypot(dx, dy)
    if depth <= 0 or d == 0:
        t.setpos(x2, y2)
        return

    # 三等分点
    xA = x1 + dx / 3.0
    yA = y1 + dy / 3.0
    xB = x1 + 2.0 * dx / 3.0
    yB = y1 + 2.0 * dy / 3.0

    # 等边三角形高度
    r = d / 3.0
    h = r * math.sqrt(3) / 2.0
    mx = (x1 + x2) / 2.0
    my = (y1 + y2) / 2.0

    # 顶点方向：默认取“右法向量”。如果你发现凸起在内侧，
    # 把下面 nx,ny 改成 ( -dy/d, dx/d ) 即可反过来。
    nx = dy / d
    ny = -dx / d
    xC = mx + h * nx
    yC = my + h * ny

    # 四段递归拼接（注意：假设 turtle 当前在起点）
    drawKochSF(x1, y1, xA, yA, t, depth=depth - 1)
    drawKochSF(xA, yA, xC, yC, t, depth=depth - 1)
    drawKochSF(xC, yC, xB, yB, t, depth=depth - 1)
    drawKochSF(xB, yB, x2, y2, t, depth=depth - 1)


def drawSierpinskiTriangle(x1, y1, x2, y2, x3, y3, t, depth: int = 4) -> None:
    """
    递归绘制谢尔平斯基三角形（只画外轮廓的三角网格）。
    base case(depth==0)：画一个三角形轮廓；
    递归：把三角形分成 4 个等边三角形，删除中间那个，只递归 3 个角三角形。
    """
    if depth <= 0:
        draw_triangle(x1, y1, x2, y2, x3, y3, t)
        return

    # 三边的中点
    mx12 = (x1 + x2) / 2.0
    my12 = (y1 + y2) / 2.0
    mx23 = (x2 + x3) / 2.0
    my23 = (y2 + y3) / 2.0
    mx13 = (x1 + x3) / 2.0
    my13 = (y1 + y3) / 2.0

    d = depth - 1

    # 三个角三角形
    drawSierpinskiTriangle(x1, y1, mx12, my12, mx13, my13, t, depth=d)
    drawSierpinskiTriangle(mx12, my12, x2, y2, mx23, my23, t, depth=d)
    drawSierpinskiTriangle(mx13, my13, mx23, my23, x3, y3, t, depth=d)

if __name__ == "__main__":
    main()