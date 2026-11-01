# 实例方法
# 定义一个person类
class Person:
    # 初始化方法
    def __init__(self, name, age, gender):
        # 给实例添加属性
        self.name = name
        self.age = age
        self.gender = gender

    # 自定义方法（给实例添加行为）
    def speak(self, msg):
        print(f'我叫{self.name},年龄是{self.age},性别是{self.gender},我想说：“{msg}”')

    # 自定义方法（给实例添加行为）
    def run(self, distance):
        print(f'{self.name}正在跑步，已经跑了{distance}米')
    # 自定义方法在类身上，但是供实例调用


# 创建实例对象
p1 = Person('胡图图', 7, '男')
print(p1.__dict__)
# 通过实例调用实例方法
p1.speak('我是图图小淘气，面对世界很好奇')
p1.run(400)
# 通过类调用实例方法（能调用，不推荐，代码冗余）
Person.run(p1, 100)
