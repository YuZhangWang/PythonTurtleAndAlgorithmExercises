# @author: YuZhangWang
# @date: 2022-02-13 17:32:32
# @link: https://yuzhang.wang/

# P93 3.2
def DayUp(Df):
    Dayup = 1
    for Index in range(365):
        Dayup = Dayup * 1 if Index % 7 in [0, 1, 2] else Dayup * (1 + Df)
    print("连续学习365天后能力值为:{:.2f}".format(Dayup))


Dayfactor = 0.01
DayUp(Dayfactor)
