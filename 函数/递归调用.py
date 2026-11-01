# 递归调用（递归）（函数自己调用自己的一种操作）
# 多次递归调用必然涉及压栈和出栈！！！！！
# 打印n遍你好啊（从大到小）
def welcome(n):
    print(f'你好啊{n}')
    if n > 1:
        welcome(n - 1)


welcome(4)


# 打印n遍你好啊（从小到大）
def welcome(n):
    if n > 1:
        welcome(n - 1)
    print(f'你好啊{n}')  # 原理为栈结构，先进入栈的后出栈（先入后出）


welcome(4)