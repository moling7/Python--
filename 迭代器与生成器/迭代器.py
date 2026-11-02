# 知识点1:能被 for 循环遍历的对象，被称为：可迭代对象（iterable）
names = ["张三", "李四", "王五"]
citys = ("北京", "上海", "深圳")
msg = "hello"  # 以上均为可迭代对象
age = 10  # 不是可迭代对象


def test():
    pass


for item in names:
    print(item)

# 知识点2：可迭代对象（iterable）能调用到__iter__方法
names = ["张三", "李四", "王五"]
citys = ("北京", "上海", "深圳")
msg = "hello"
age = 10


def test():
    pass


# names.__iter__()
# citys.__iter__()
# msg.__iter__()
print(hasattr(names, "__iter__"))  # hasattr查看对象身上是否有某些属性
print(hasattr(citys, "__iter__"))
print(hasattr(msg, "__iter__"))
print(hasattr(age, "__iter__"))
print(hasattr(test, "__iter__"))

# 知识点3：调用__iter__方法会得到：迭代器（iterator）
# 备注一：__iter__是一个魔法方法，当调用iter函数时，__iter__会自动调用
# 备注二：可迭代对象.__iter__()等价于 iter（可迭代对象）
# 备注三：如果iter(obj)能得到一个迭代器（iterator），那obj就是可迭代对象
names = ["张三", "李四", "王五"]
citys = ("北京", "上海", "深圳")
msg = "hello"
print(names.__iter__())
print(citys.__iter__())
print(msg.__iter__())

# 知识点4：迭代器（iterator）拥有__next__方法，每次调用都会根据当前的状态，返回下一个元素
# 备注一：迭代器.__next__()等价于next(迭代器)
# 备注二：当所有元素被取出，若继续调用__next__方法，Python会抛出StopIteration
names = ["张三", "李四", "王五"]
it = iter(names)
print(it.__next__())
print(it.__next__())
print(next(it))

# for循环背后的工作逻辑
names = ["张三", "李四", "王五"]
# 编写for循环遍历names列表
for item in names:
    print(item)
# for循环背后的工作逻辑
# 1.调用【可迭代对象的__iter__方法】获取到一个迭代器
names = ["张三", "李四", "王五"]
it = iter(names)
# 2.开启一个无限循环
while True:
    try:
        # 3.调用__next__方法，获取下一个元素
        item = next(it)
        print(item)
    except StopIteration:
        # 捕获StopIteration异常
        break

# 知识点5：迭代器（iterator）也拥有__iter__方法，并且其返回值是迭代器本身
# 这么设计的原因如下：让for循环也能遍历迭代器（即：为了让iter(迭代器)不出错）
names = ["张三", "李四", "王五"]
it = iter(names)
print(iter(it))

# 知识点6：迭代器协议
# 1.能被iter()接受
# 2.能被next()一步一步取值
