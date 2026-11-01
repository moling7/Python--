#多重继承
#概念：多重继承指一个子类继承多个父类，从而拥有多个父类的属性及方法
#举例：孩子不只继承父亲的基因，还继承母亲的基因
class Person:
    def __init__(self,name,age,gender):
        self.name=name
        self.age=age
        self.gender=gender
    def speak(self,msg):
        print(f'我叫{self.name},年龄是{self.age},性别是{self.gender},我想说：“{msg}”')
class Worker:
    def __init__(self,company):
        self.company=company
    def work(self):
        print(f'我在{self.company}做兼职')
class Student(Person,Worker):
    def __init__(self,name,age,gender,company,stu_id,grade):
        #有多个父类时，通过类名调用初始化方法（注意：类名调用时记得括号内加self）
        Person.__init__(self,name,age,gender)
        Worker.__init__(self,company)
        self.stu_id=stu_id
        self.grade=grade
    def study(self):
        print('我在努力学习，争取得到{self.garde}的第一名')
s1=Student('doubao',18,'女','豆包','2025001','豆包')
print(s1.__dict__)
s1.speak('I')
s1.work()
s1.study()
#类的__mro__属性：用于记录属性和查找的顺序
#通过实例去查找属性或方法时，先查找自身，没有时就按__mro__记录的顺序查找
print(Student.__mro__)
#本查找中先查Student自身，再查Person，再查Worker，最后是object（Python的内置类）