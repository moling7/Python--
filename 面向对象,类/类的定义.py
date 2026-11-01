# 类的定义
# 语法:class 类名：
# 定义一个person类（类名通常使用大驼峰写法）
# 当一个函数被定义在了类中时，那这个函数就被称为：方法
# __init__方法：初始化方法，主要作用：给当前正在创建的实例对象添加属性
# __init__方法收到的参数：1.正在创建的实例对象（self）2.其他的自定义函数
# 当我们以后编写代码去创建这个Person类实例的时候，Python会自动调用__init__
class Person:
    # 初始化方法
    def __init__(self, name, age, gender):
        # 给实例添加属性（语法为：self.属性名＝值）
        self.name = name
        self.age = age
        self.gender = gender


# 创建Person类的实例对象
p1 = Person('张三', 7, '男')
p2 = Person('李四', 20, '女')
# 实例不可直接打印,通过点语法可以访问或修改实例上的属性（单个属性）
print(p1.name)
print(p1.age)
print(p1.gender)
print('·' * 20)
print(p2.name)
print(p2.age)
print(p2.gender)
p1.name = '胡图图'
print(p1.name)
# 通过 实例.__dict__3可以查看实例身上的所有属性
print(p1.__dict__)
print(p2.__dict__)
# 实例创建完毕后，依然可以通过 实例.属性名＝值 去给实例追加属性
# 给p1追加一个家庭住址
p1.address = '翻斗花园'
print(p1.__dict__)
# 通过type函数，可以查看某个实例对象，是由哪个类创建出来的
print(type(p1))
