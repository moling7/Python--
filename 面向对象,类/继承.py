# 继承
# 定义一个person类
class Person:
    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender

    def speak(self, msg):
        print(f'我叫{self.name},年龄是{self.age},性别是{self.gender},我想说：“{msg}”')
    # 定义一个student类（子类，派生类），继承自Person类（父类，超类，基类）


class Student(Person):
    # 拥有父类的实例属性（代码飘红时使用pass略过）
    pass


# 创建student的实例对象
s1 = Student('胡图图', 8, '男')
# 若创建实例属性数超过父类属性数，自身需重新创建__init__方法，否则报错
# 在子类中两种调用父类的初始化方法，来实现继承属性，如下：
# 方法一：当子类与父类有相同的实例属性时可以用super().__init__(相同的实例属性)
# class Student(Person):
#   def __init__(self,name,age,gender,······):
#       super().__init__(name,age,gender)
#       ······  #更推荐
# 方法二：
# class Student(Person):
#   def __init__(self,name,age,gender,······):
#       Person.__init__(self,name,age,gender)
#       ······
print(s1.__dict__)
# 查找自定义方法的过程：1.实例自身（s1）＝>2.Student类=>3.Person类
s1.speak('我是图图小淘气，面对世界很好奇')
