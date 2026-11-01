# 全局作用域vs局部作用域（作用域是变量能起作用的范围）
# 全局对局部有影响，局部对全局无影响，若想有影响需加入global函数
a = 100
b = 200


def test():
    c = 200
    d = 300
    print(a)
    print(b)
    print(c)
    print(d)


test()
print(a)
a = 100
b = 200


def test():
    c = 200
    d = 300
    global a  # 影响全局中的变量a
    a = 300
    print(a)
    print(b)
    print(c)
    print(d)


test()


# 局部作用域与局部变量，在函数调用时创建，在执行结束后销毁
# 全局作用域与全局变量，在程序调用时创建，在程序结束后销毁