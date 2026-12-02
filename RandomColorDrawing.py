# @author: YuZhangWang
# @date: 2022-02-13 17:32:32
# @link: https://yuzhang.wang/

import turtle as t
import random as rd


# 颜色随机函数
def Rgb():
    Radius = rd.uniform(0, 1)
    SeventhValue = rd.uniform(0, 1)
    SecondValue = rd.uniform(0, 1)
    t.pencolor(Radius, SeventhValue, SecondValue)


# 彩色蟒蛇
def Colourful():
    t.setup(650, 350, 200, 200)
    t.penup()
    t.fd(-250)
    t.pendown()
    t.pensize(25)
    Rgb()
    t.seth(-40)
    for _Index in range(4):
        Rgb()
        t.circle(40, 80)
        Rgb()
        t.circle(-40, 80)
        Rgb()
    Rgb()
    t.circle(40, 80 / 2)
    Rgb()
    t.fd(40)
    Rgb()
    t.circle(16, 180)
    Rgb()
    t.fd(40 * 2 / 3)
    t.done()


Colourful()
