# 方法重写
# 定义一个person类
class Person:
    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender

    def speak(self, msg):
        print(f'我叫{self.name},年龄是{self.age},性别是{self.gender},我想说：“{msg}”')
    # 定一个Student类，使他继承自Perosn类


class Student(Person):
    def __init__(self, name, age, gender, stu_id, grade):
        super().__init__(name, age, gender)
        self.stu_id = stu_id
        self.grade = grade

    # 方法重写：当子类中定义了一个与父类中相同的方法，那么子类中的方法就会「覆盖」掉父类中的方法
    def speak(self, msg):
        # 若想保留父类中的自定义方法，用下方的super
        super().speak(msg)
        print(f'我是一名学生，学号是{self.stu_id},是{self.grade},我想说：{msg}')


s1 = Student('胡图图', 8, '男', '2026001', '幼儿园')
s1.speak('我是图图小淘气，面对世界很好奇')
print(s1.__dict__)