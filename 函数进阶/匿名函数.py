# 概念：所谓『匿名函数』，就是没有名字的函数，它无需使用 def 关键字去定义
# 语法：Python 中使用 lambda 关键字来定义『匿名函数』，格式为：lambda 参数：表达式
# 使用场景：当一个函数只用一次、只做一点点小事，使用匿名函数会更简洁
# 使用普通函数实现计算效果
def calculate(x, y):
    return x + y


def calculate2(x, y):
    return x * y


def calculate3(x, y):
    return x - y


def add(func, x, y):
    return func(x, y)


add1 = add(calculate, 10, 20)
add2 = add(calculate2, 10, 20)
add3 = add(calculate3, 10, 20)
print(add1, add2, add3)


# 匿名函数（表达式的值作为返回值，无须使用 return）
add1 = lambda x, y: x + y
add2 = lambda x, y: x * y
add3 = lambda: "我是add函数"
result1 = add1(10, 20)
result2 = add2(10, 20)
print(result1, result2)
print(add3())


# 使用匿名函数实现计算效果(注释为函数实现计算)
# def add(a,b):
#    return a+b
# def caculate(func,a,b):
#    print(f'计算结果为:{func(a,b)}')
# caculate(add,10,20)
def caculate(func, a, b):
    print(f"计算结果为:{func(a,b)}")


caculate(lambda x, y: x + y, 20, 10)
# 注意点
# 1.只能写一行，不能写多行代码
# 2.不能写代码块（if，for，while）
# 3.冒号右边必须是表达式，而且只能写一个表达式
# 4.表达式结果自动转化为返回值
