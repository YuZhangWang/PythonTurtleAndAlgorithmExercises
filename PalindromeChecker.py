# @author: YuZhangWang
# @date: 2022-02-13 17:32:32
# @link: https://yuzhang.wang/

# P93 3.4
def Palindrome():
    FirstValue = input("请输入任意一位自然数:")
    SecondValue = FirstValue[::-1]
    if FirstValue == SecondValue:
        print("{}是回文数".format(FirstValue))
    else:
        print("{}不是回文数".format(FirstValue))


Palindrome()
