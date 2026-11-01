# 错误：代码本身有错误，解释器无法执行代码——无法通过异常处理机制解决（非常低级）
# 异常：代码在语法上没有问题，在执行过程中出现问题——可以通过异常处理机制解决
# 一些开发中常见的异常：
# 1.ZeroDivisionError:当除数为0时触发
# num1=100
# num2=0
# result=num1/num2
# 2.TypeError:当操作的类型数据不正确或不兼容时触发
# result=10+'20'
# AttributeError:当对象没有指定的对象或方法时触发
# 演示一：
# class Person:
#    def __init__(self, name, age):
#        self.name = name
#        self.age = age
# p1 = Person("wanqi", 18)
# print(p1.friend)
# 演示二：
# nums = [10, 20, 30]
# nums.add(40)
# IndexError：当索引超出范围（索引越界）时触发
# nums = [10, 20, 30]
# print(nums[3])
# NameError:当时用了不存在的变量时触发
# print(school)
# KeyError:当访问了不存在的key时触发
# person = {"name": "张三", "age": 18}
# print(person["gender"])
# ValueError:当值不合法，但类型正确时触发
int('hello')