# @author: YuZhangWang
# @date: 2022-02-13 17:32:32
# @link: https://yuzhang.wang/


def Judge():
    CountValue = 0
    for Index in range(2000, 3201):
        if Index % 7 == 0 and Index % 5 != 0:
            CountValue += 1
            if CountValue % 6 != 0:
                print("%6d" % Index, end="")
            else:
                print("%6d" % Index)


Judge()
