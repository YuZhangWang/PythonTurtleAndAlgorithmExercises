# @author: YuZhangWang
# @date: 2022-02-13 17:32:32
# @link: https://yuzhang.wang/

import turtle as t


def Hexagons():
    t.setup(650, 350, 200, 200)
    t.seth(30)
    for _Index in range(6):
        t.fd(30)
        t.left(120)
        t.fd(30)
        t.left(120)
        t.fd(30)
        t.left(120)

        t.fd(30)
        t.right(60)
    t.done()


Hexagons()
