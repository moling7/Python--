#两个常用方法
#定义一个person类
class Person:
    def __init__(self,name,age,gender):
        self.name=name
        self.age=age
        self.gender=gender
#定一个Student类，使他继承自Perosn类
class Student(Person):
    def __init__(self,name,age,gender,stu_id,grade):
        super().__init__(name,age,gender)
        self.stu_id=stu_id
        self.grade=grade
p1=Person('张三',18,'男')
s1=Student('胡图图',8,'男','2026001','幼儿园')
#方法一：isinstance(instance,Class)
#作用：判断某个对象是否为指定类或其子类的实例
print(isinstance(s1,Student))
print(isinstance(p1,Person))
print(isinstance(s1,Person))
print(isinstance(p1,Student))
#方法二：issubclass(Class1,Class2)
#作用：判断某个类是否是另一个类的子类
print(issubclass(Person,Student))
print(issubclass(Student,Person))