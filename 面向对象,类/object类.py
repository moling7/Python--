# object类
# Python中所有的类都继承了object类，即object类是所有类的顶层父类
# 因为object是所有类的父类，所以Python中的所有对象，都间接是object类的实例
# 所有的对象都继承了object所提供的各种属性和方法，从而保证了每个对象都具备统一的基本能力
# for循环遍历得到object身上的属性
for key in object.__dict__:
    print(key)
# 查看对象本身的东西print(p1.__dict__)
# 查看对象可以访问到的东西（自己的和继承的）print(dir(p1))
