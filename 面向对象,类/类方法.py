# 类方法
# 下行为模块知识，获取当前年份
from datetime import datetime


# 定义一个person类
class Person:
    # 类属性
    max_age = 120
    planet = '地球'

    # 初始化方法
    def __init__(self, name, age, gender):
        # 给实例添加属性
        self.name = name
        self.age = age
        self.gender = gender

    # speak方法,run方法均为实例方法
    def speak(self, msg):
        print(f'我叫{self.name},年龄是{self.age},性别是{self.gender},我想说：“{msg}”')

    def run(self, distance):
        print(f'{self.name}正在跑步，已经跑了{distance}米')

    # 使用@classmethod装饰过的方法就叫类方法
    # 类方法收到的参数：1.当前类本身（cls） 2.也能收到自定义参数
    # 因为收到了cls参数，所以类方法是可以访问类属性的
    # 类方法通常用于：与类相关的逻辑（例如：操作类级别的信息、一些工厂方法）
    # 工厂方法：不通过类名去创建实例对象，而是通过Person.create(),创造实例对象，这个方法就叫做工厂方法「create也可以用其他的单词代替」
    @classmethod  # 装饰器，装饰与它紧紧相连的最近方法
    def change_planet(cls, value):  # 接收参数为类本身
        cls.planet = value

    # 工厂方法的事例如下
    @classmethod
    def create(cls, info_str):
        # 从info_str中获取有效信息（部分语法见字符串节）
        name, year, gender = info_str.split('-')  # 此写法可以将原本形成的列表分散为三个变量
        # 注意此时的几个变量为字符串类型
        # 获取当前年份
        current_year = datetime.now().year
        # 计算年龄
        age = current_year - int(year)
        # 创建Person类的实例对象
        return cls(name, age, gender)


# 类方法需要通过类调用
# Person.类方法（）
# 修改类属性
Person.change_planet('火星')
print(Person.__dict__)
# 工厂方法
p3 = Person.create('胡图图-2016-男')
print(p3.__dict__)
# 注意点：类方法也能通过实例调用，但是非常不推荐
