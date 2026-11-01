# 面向对象
# 实例属性
# 定义一个person类（类名通常使用大驼峰写法）
class Person:
    # 初始化方法
    def __init__(self, name, age, gender):
        # 给实例添加属性（语法为：self.属性名＝值），叫做实例属性
        # 不一定要用self.属性名＝值，也可以用具体实例替代self
        self.name = name
        self.age = age
        self.gender = gender


# 创建Person类的实例对象
p1 = Person('张三', 7, '男')
p2 = Person('李四', 20, '女')
p1.address = '翻斗花园'


# 实例属性只能通过实例访问，不能通过类访问
# 每个实例都有「独一份」的实例属性
# 面向对象
# 实例属性
# 定义一个person类（类名通常使用大驼峰写法）
class Person:
    # 初始化方法
    def __init__(self, name, age, gender):
        # 给实例添加属性（语法为：self.属性名＝值），叫做实例属性
        # 不一定要用self.属性名＝值，也可以用具体实例替代self
        self.name = name
        self.age = age
        self.gender = gender


# 创建Person类的实例对象
p1 = Person('张三', 7, '男')
p2 = Person('李四', 20, '女')
p1.address = '翻斗花园'
# 实例属性只能通过实例访问，不能通过类访问
# 每个实例都有「独一份」的实例属性
