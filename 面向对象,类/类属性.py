# 面向对象
# 类属性
# 定义一个person类
class Person:
    # max_age、planet都是类属性，类属性是保存在类身上的
    # 类属性可以通过类访问，也可以通过实例访问
    # 类属性通常用于保存：公共数据
    max_age = 120
    planet = '地球'

    # 初始化方法
    def __init__(self, name, age, gender):
        # 给实例添加属性
        self.name = name
        self.gender = gender
        # 使年龄不超过所给的最大年龄
        if age <= Person.max_age:
            self.age = age
        else:
            print(f'您的年龄超过了最大年龄，最大年龄为{Person.max_age}')
            self.age = Person.max_age


# 验证类属性是保存在类身上的(用下面注释内的函数验证)
# print(Person.__dict__)
# 验证实例身上是没有类属性的(用下面注释内的函数验证)
# 创建Person类的实例对象
p1 = Person('张三', 7, '男')
p2 = Person('李四', 20, '女')
print(p1.__dict__)
print(p2.__dict__)
# 用实例访问类属性
print(p1.max_age)  # 如自定义方法中的查找过程，见上
# 测试年龄超出范围
p1 = Person('张三', 250, '男')
print(p1.__dict__)
# 注意：进行【实例.属性名＝值】操作时，只会对实例自身的属性起作用，不会影响类属性
