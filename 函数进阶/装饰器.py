# 装饰器（函数装饰器、类装饰器）
# 函数装饰器
# 1.装饰器是一种【可调用对象】(通常是函数)，他能接收一个函数作为参数，并且会返回一个新函数
# 2.装饰器可以在不修改原函数代码的前提下，增强或改变原函数功能
# 关键点
# 1.接收被装饰的函数、同时返回新函数（wrapper）
# 2.装饰器“吐出来”的是wrapper函数，以后别人调用的也是wrapper函数
# 3.为了保证参数的兼容性，wrapper函数要通过*args、**kwargs接收参数
# 4.wrapper函数中主要做的是：调用原函数（被装饰的函数）、执行其他逻辑、但要记得将原函数的返回值return回去
# 实际应用：在不改变原函数的前提下，给函数统一加上：日志，计时，校验，缓存等功能
def say_hello(func):
    def wrapper(*args, **kwargs):  # 打包接收参数
        print("我要开始计算了")
        return func(*args, **kwargs)  # 调用传递参数

    return wrapper


@say_hello
def add(x, y, z):
    res = x + y + z
    print(f"{x}与{y}和{z}相加的结果是{res}")
    return res


# 正常调用add函数
result = add(10, 20, 30)
print(result)


# 需求：在不修改add函数的前提下，给add函数增加一些额外的功能，例如：计算前先打印一句欢迎语
# 实现方案：使用装饰器
# 下面为手动装饰，写起来麻烦一些  推荐：@装饰器名
# add_pro=say_hello(add)
# result=add_pro(10,20,30)
# print(result)
# 进阶：带参数的装饰器(三层嵌套，外层接收配置，中间层接收函数，内层接收具体参数)
def say_hello(msg):
    def outer(func):
        def wrapper(*args, **kwargs):
            print(f"我要开始进行{msg}计算了")
            return func(*args, **kwargs)

        return wrapper

    return outer


@say_hello("加法")
def add(x, y, z):
    res = x + y + z
    print(f"{x}与{y}和{z}相加的结果是{res}")
    return res


@say_hello("减法")
def sub(x, y, z):
    res = x - y - z
    print(f"{x}与{y}和{z}相减的结果是{res}")
    return res


result = add(10, 20, 30)
result = sub(10, 20, 30)


# 进阶：多个装饰器一起使用
def test1(func):
    print("我是test1函数")

    def wrapper(*args, **kwargs):
        print("我是test1追加逻辑")
        return func(*args, **kwargs)

    return wrapper


def test2(func):
    print("我是test2函数")

    def wrapper(*args, **kwargs):
        print("我是test2追加逻辑")
        return func(*args, **kwargs)

    return wrapper


@test1
@test2
def add(x, y):
    res = x + y
    print(f"{x}与{y}相加的结果是{res}")
    return res


result = add(12, 13)
print(result)


# 先调用先打印，先装饰先靠近装饰内容
# 类装饰器
# 1.包含__call__方法的类，就是类装饰器
# 2.像调用函数一样，去调用类装饰器的实例对象，就会触发__call__方法的调用
# 3.__call__方法通常接收一个函数作为参数，并且会返回一个新函数
class SayHello:
    def __call__(self, func):
        def wrapper(*args, **kwargs):
            print("我要开始计算了")
            return func(*args, **kwargs)

        return wrapper


# 使用@语法糖使用类装饰器
@SayHello()  # 类装饰器必须要装上一对圆括号
def add(x, y):
    res = x + y
    print(f"{x}与{y}相加的结果是{res}")
    return res


result = add(12, 13)
print(result)


# 使用SayHello去装饰add函数（手动装饰）
# say=SayHello()
# add_pro=say(add)
# result=add_pro(10,20)
# print(result)
# 带参数的类装饰器
class SayHello:
    def __init__(self, msg):
        self.msg = msg

    def __call__(self, func):
        def wrapper(*args, **kwargs):
            print(f"我要开始{self.msg}计算了")
            return func(*args, **kwargs)

        return wrapper


@SayHello("加法")
def add(x, y):
    res = x + y
    print(f"{x}与{y}相加的结果是{res}")
    return res


result = add(12, 13)
print(result)


# 多个类装饰器的使用
class Test1:
    def __call__(self, func):
        def wrapper(*args, **kwargs):
            print("我是Test1追加的逻辑")
            return func(*args, **kwargs)

        return wrapper


class Test2:
    def __call__(self, func):
        def wrapper(*args, **kwargs):
            print("我是Test2追加的逻辑")
            return func(*args, **kwargs)

        return wrapper


@Test1()
@Test2()
def add(x, y):
    res = x + y
    print(f"{x}与{y}相加的结果是{res}")
    return res


result = add(12, 13)
print(result)
