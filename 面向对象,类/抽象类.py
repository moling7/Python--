# 抽象类
from abc import ABC, abstractmethod  # 模块引入ABC


# 「抽象类」是一种不能实例化的类，它通常作为“规范”，让子类去继承，并实现其中定义的「抽象方法」
# Mustrun类一旦继承了ABC类，那么Msutrun类就是抽象类
class Mustrun(ABC):
    @abstractmethod
    def run(self):
        pass  # 抽象类中不止可以写抽象方法，也可以写正常的方法


class Person(Mustrun):
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def run(self):  # 继承后必须实现
        print(f'我叫{self.name},年龄是{self.age},我正在奔跑')


p1 = Person('胡图图', 8)
p1.run()
