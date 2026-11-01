#三种访问权限
#公有属性，受保护的权限，私有属性
class Person:
    def __init__(self,name,age,idcard):
        #公有属性不添加下划线
        self.name=name #公有属性:当前类中、子类中、类的外部都可以访问
        #对age属性增加限制如下增加下划线_
        self._age=age #受保护的属性：当前类中、子类中都可以访问，子类外部不可以访问
        #对idcard属性增加更多限制如下添加__
        self.__idcard=idcard #私有属性：仅能在当前类中进行访问
    def speak(self):
        print(f'我叫{self.name},年龄是{self._age},身份证：{self.__idcard}')
p1=Person('wwq',18,'341623200805200458')
p1.speak()
#子类无访问self.__idcard的权限
class Student(Person):
    def hello(self):
        print(f'学生：{self.name}—{self._age}')
s1=Student('李四',18,'20081234567')
s1.hello()
#类外部无法访问如print(p1.__idcard)，会报错
#print(p1._age)理论上无法访问
#在类的外部，如果强制访问【受保护的属性】也能访问到但十分不推荐
#Python底层通过重命名的方式实现私有属性的
print(p1.__dict__)
print(p1._Person__idcard) #不推荐使用重命名方式直接获取