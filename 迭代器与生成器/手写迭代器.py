# 迭代器是一次性的，状态只会向前推进，且不会自动重置（迭代器在遍历的过程中会被“消耗”）
names = ["张三", "李四", "王五"]
it1 = iter(names)
it2 = iter(names)
print(next(it1))
print(next(it1))
print(next(it1))  # 遍历迭代器
for item in names:
    print(item)  # 遍历迭代对象
for item in it2:
    print(item)
for item in it2:
    print(item)  # 此次打印为空（被for背后逻辑except捕获）


# 需求：让for循环可以遍历Person的实例对象
# 实现方式1（最标准）：
class Person:
    def __init__(self, name, age, gender, address):
        self.name = name
        self.age = age
        self.gender = gender
        self.address = address

    def __iter__(self):
        return PersonIterator(self)


class PersonIterator:
    def __init__(
        self, p
    ):  # p为PersonIterator类实例对象的属性（同时也为Person类实例对象）
        # 保存外部传来的数据
        self.p = p
        # 设置迭代器的初始化状态（指针初始位置）
        self.index = 0
        # 配置要遍历的内容
        self.attrs = [p.name, p.age, p.gender, p.address]

    # 迭代器的__iter__方法会返回迭代器自身
    def __iter__(self):
        return self

    # 每次调用__next__方法，会根据当前状态，返回下一个值
    def __next__(self):
        # 当遍历超出范围，抛出StopIteration异常
        if self.index >= len(self.attrs):
            raise StopIteration
        # value接收下一个值
        value = self.attrs[self.index]
        # 更新迭代器状态（指针位置）
        self.index += 1
        # 返回下一个值
        return value


p1 = Person("李华", 18, "男", "安徽合肥")  # p1是可迭代对象，不是迭代器
it = iter(p1)
print(next(it))
print(next(it))
print(next(it))
print(next(it))
for item in p1:
    print(item)


# 实现方式2(伪迭代器，有问题)：
class Person:
    def __init__(self, name, age, gender, address):
        self.name = name
        self.age = age
        self.gender = gender
        self.address = address
        self.__index = 0  # 初始化索引为零，记录当前遍历的位置（仅在创建时调用，调用方法时就与此行无关了）
        self.__attrs = [name, age, gender, address]  # 将属性打包成一个列表，方便遍历

    def __iter__(self):
        self.__index = 0  # 重置指针，使迭代器状态初始化，可重复使用（但当it=iter(p1)时，遍历it会因为状态重置能多次遍历）
        return self

    def __next__(self):
        if self.__index >= len(self.__attrs):
            raise StopIteration
        value = self.__attrs[self.__index]
        self.__index += 1
        return value


p1 = Person("李华", 18, "男", "安徽合肥")  # p1是可迭代对象，不是迭代器
for item in p1:
    print(item)


# 进阶：迭代器玩的就是__next__
class Person:
    def __init__(self, name, age, gender, address):
        self.name = name
        self.age = age
        self.gender = gender
        self.address = address
        self.__index = 0
        self.__attrs = [name, age, gender, address]

    def __iter__(self):
        self.__index = 0
        return self

    def __next__(self):
        if self.__index >= len(self.__attrs):
            raise StopIteration
        value = self.__attrs[self.__index]
        # 将字符串转为大写
        if isinstance(value, str):
            value = value.upper()
        self.__index += 1
        return value


p1 = Person("zhangsan", 18, "男", "安徽合肥")
for item in p1:
    print(item)
