# 可变参数
# 可变位置参数(在形参名前加*，可以将任意数量的位置参数，合成一个元组)
def test1(*args):
    print(args)


test1('moling', 17, '男', 183)


# 可变关键字参数(在形参名前加**，可以将任意数量的关键字参数，合成一个字典)
def test2(**kwargs):
    print(kwargs)


test2(name='moling', age=17, gender='男', height=183)


# 二者可以同时使用，但可变位置参数要在前面
def test(*args, **kwargs):
    print(args)
    print(kwargs)


test(18, 183, '墨灵', height=183, age=18)