# 面向对象
# 自定义方法
# 定义一个person类（类名通常使用大驼峰写法）
class Person:
    # 初始化方法（给实例添加属性）
    def __init__(self, name, age, gender):
        # 给实例添加属性（语法为：self.属性名＝值）
        self.name = name
        self.age = age
        self.gender = gender

    # 自定义方法（给实例添加行为）
    # speak方法收到的参数是：1.调用speak方法的实例对象（self）2.其他参数
    # speak方法只有一份，保存在Person类的身上，所有Person类的实例对象都可以调用speak方法
    def speak(self, msg):
        print(f'我叫{self.name},年龄是{self.age},性别是{self.gender},我想说：“{msg}”')


# 创建Person的实例对象
p1 = Person('张三', 18, '男')
# Person的实例对象身上是没有speak方法的
# 实例对象调用speak方法
# 当执行p1.speak()调用时，查找speak方法的过程：1.实例对象自身（p1）＝>2.实例的“缔造者”的身上（Person）
p1.speak('好好学习')
# 不需要调用print函数
