# 重新认识函数
# 1.函数也是对象「print(type())查看类型」
a1 = 100  # int类实例对象
a2 = "Hello World"  # str类的实例对象
a3 = [12, 13, 14, 15]  # list类的实例对象


def welcome():  # function的实例对象
    print("你好啊")


# 2.函数可以动态添加属性
# 3.函数可以赋值给变量
def welcome():
    print("你好啊")


welcome.a = 1
welcome.b = "Hello World"
say_hello = welcome
say_hello()
print(say_hello.b)
# 4.可变参数VS不可变参数
# 不可变参数
a = 666


def number(data):
    print("data修改前", data, id(data))
    data = 888
    print("data修改后", data, id(data))


number(a)
# 可变参数
a = [10, 20, 30, 40, 50]


def number(data):
    print(data)
    data[2] = 66
    print(data)


number(a)
print(a)


# 5.函数也可以作为参数
def welcome():
    print("你好啊")


def hello(a):
    print("函数被调用了")
    a()


hello(welcome)


# 6.函数也可以作为返回值
def welcome():
    print("你好啊")

    def msg(m):
        print(m)

    return msg


result = welcome()
result("你好啊")
