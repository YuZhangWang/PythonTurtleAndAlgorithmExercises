# @author: YuZhangWang
# @date: 2022-02-13 17:32:32
# @link: https://yuzhang.wang/


def Judge():
    CountValue = 0
    for Index in range(1000, 3001):
        if Index % 2 == 0:
            CountValue += 1
            if CountValue % 33 != 0 and Index != 3000:
                print("%6d" % Index, end="")
            else:
                print("%6d" % Index)


Judge()
