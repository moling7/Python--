# 逻辑运算符（and，or，not）

# and判断两边是否均正确，具备“逻辑断路”的能力
# “逻辑短路”：例如print(False and 3/0)（3/0无法运算），但前面已经错误，后面不进行运算，结果为false
print(False and 3 / 0)  # 当左边正确（True）时，运算继续，后续报错,从左往右进行计算
# and打印出的并不一定是布尔值，也可能是计算出的结果
# 规则：如果左边错误，打印出左边，否则打印出右边的值
# 若参与运算的不是布尔值，Python会转化为布尔值，再进行逻辑运算
print(2 - 2 and True)
print("" and False)
print(9 + 7 and False)
print(3 + 5 and 3 * 6)
print(True and 3 + 4)

# or判断两边是否有一个正确，有一个正确即为True，同样具备“逻辑短路”的能力
# or打印出的并不一定是布尔值，也可能是计算出的结果
# 规则：如果左边正确，打印出左边，否则打印出右边的值
# 若参与运算的不是布尔值，Python会转化为布尔值，再进行逻辑运算
print(2 - 2 or True)
print("" or False)
print(3 + 5 or 3 * 6)
print(True or 3 + 4)

# not对一个值进行取反
# 若参与运算的不是布尔值，Python会转化为布尔值，再进行逻辑运算
print(not True)
