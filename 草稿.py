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
