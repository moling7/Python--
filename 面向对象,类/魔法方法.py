# 魔法方法（魔术方法）
# 概念：以__xxx__命名的特殊方法（双下划线开头和结尾）
# 特点：不需要我们手动调，我们只需要准备好这些方法，Python会在特定场景下，去自动调用
# 常用的六个魔法方法
class Person:
    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender

    # 1.当执行print(Person的实例对象)或str（Person的实例对象）调用__str__
    def __str__(self):
        return f'{self.name}-{self.age}-{self.gender}'

    # 2.当执行len(Person的实例对象)调用__len__
    def __len__(self):
        return len(p1.__dict__)

    # 3.当执行 Person实例对象1<Person实例对象2 时调用__lt__
    def __lt__(self, other):
        return self.age < other.age

    # 4.当执行 Person实例对象1>Person实例对象2 时调用__gt__
    def __gt__(self, other):
        return self.age > other.age

    # 5.当执行 Person实例对象1==Person实例对象2 时调用__eq__
    def __eq__(self, other):
        return self.__dict__ == other.__dict__

    # 6.当访问Person实例对象身上不存在的属性时调用__getattr__
    def __getattr__(self, item):
        return f'您访问的{item}不存在'


p1 = Person('张三', 18, '男')
p2 = Person('lisi', 22, '男')
print(p1)
res = len(p1)
print(res)
print(p1 < p2)
print(p1 > p2)
# 当不使用魔法方法判断p1==p2时，比较的是二者的文件地址
print(p1 == p2)
print(p1.address)
