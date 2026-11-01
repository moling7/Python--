# 高阶函数：当一个函数的【参数是函数】或【返回值是参数】，那该函数就是【高阶函数】
# 高阶函数的意义：
# 1.代码复用性高：可以把行为“独立出去”，传入不同函数实现不同逻辑
# 2.能让代码更灵活更通用
# 3.高阶函数：是装饰器，闭包的基础
def inf(msg):
    return "正确," + msg


def error(msg):
    return "错误," + msg


def log(func, text):
    print(func(text))


log(inf, "这是一个正确的消息")
log(error, "这是一个错误的消息")
