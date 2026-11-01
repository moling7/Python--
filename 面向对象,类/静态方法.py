# 静态方法
from datetime import datetime


# 定义一个person类
class Person:
    # 初始化方法，给实例添加属性
    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender

    # 静态方法
    # 使用@staticmethod装饰过的方法为静态方法，保存在类身上
    # 静态方法只是单纯的定义在类中，它不会收到self，cls参数，它收到的都是自定义参数
    # 由于静态方法没有收到self，cls参数，所以其内部不会访问任何：类和实例相关内容
    # 静态方法通常用于定义：与类相关的工具方法
    @staticmethod
    def is_adult(year):
        # 获取当前年份
        current_year = datetime.now().year
        # 计算年龄
        age = current_year - year
        # 返回结果（成年True，未成年False）
        return age >= 18

    @staticmethod
    def mask_idcard(idcard):
        # 对身份证号进行掩盖，保留前六位与后四位，隐藏中间八位
        return idcard[:6] + '********' + idcard[-4:]  # 字符串的切片操作


# 静态方法需要通过类去调用
result1 = Person.is_adult(1998)
print(result1)
result2 = Person.mask_idcard('341623200005200318')
print(result2)
# 注意点：通过实例也能调用到这个静态方法，但非常不推荐
