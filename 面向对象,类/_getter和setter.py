# _getter和setter
class Person:
    def __init__(self, name, age, idcard):
        # 公有属性不添加下划线
        self.name = name  # 公有属性:当前类中、子类中、类的外部都可以访问
        # 对age属性增加限制如下增加下划线_
        self._age = age  # 受保护的属性：当前类中、子类中都可以访问，子类外部不可以访问
        # 对idcard属性增加更多限制如下添加__
        self.__idcard = idcard  # 私有属性：仅能在当前类中进行访问

    # 注册age属性getter方法，当访问Person实例的age属性时，下面的age方法就会被自动调用
    @property
    def age(self):
        return self._age

    # 注册age属性setter方法，当修改Person实例的age属性时，下面的age方法就会被自动调用
    @age.setter
    def age(self, value):
        self._age = value


p1 = Person('张三', 18, '31829910038467')
print(p1.name)
print(p1.age)
p1.age = 99
print(p1.age)
