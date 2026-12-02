# @author: YuZhangWang
# @date: 2022-02-13 17:32:32
# @link: https://yuzhang.wang/


def License():
    for Index in range(32, 99):
        FirstValue = pow(Index, 2)
        SecondValue = FirstValue // 1000
        ThirdValue = (FirstValue - SecondValue * 1000) // 100
        FourthValue = (FirstValue - SecondValue * 1000 - ThirdValue * 100) // 10
        FifthValue = FirstValue - SecondValue * 1000 - ThirdValue * 100 - FourthValue * 10
        if SecondValue == ThirdValue and FourthValue == FifthValue and SecondValue != FourthValue:
            print("该卡车车牌号为:{}".format(FirstValue))


License()
