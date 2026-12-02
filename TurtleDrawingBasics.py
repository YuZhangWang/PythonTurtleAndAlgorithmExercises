# @author: YuZhangWang
# @date: 2022-02-13 17:32:32
# @link: https://yuzhang.wang/

import turtle as t


# 画
def Isdrawing():
    t.pendown()
    t.fd(40)


# 不画
def Notdrawing():
    t.penup()
    t.fd(20)


def Quadrilateral():
    t.Screen().setup(600, 600, 0, 0)
    for Index in range(1, 5):
        Notdrawing()
        Isdrawing()
        Notdrawing()
        t.seth(Index * 90)
    t.done()


Quadrilateral()
