# 1.Python 中的 with 主要用于管理程序中“需要成对出现的操作”，例如：
#    上锁/解锁
#    打开/关闭
#    借用/归还

# 2.最终目标：编码者只管做具体的事，“进入”和“离开”的事，让Python自动处理

# 3.语法格式如下：
# with 能得到一个上下文管理器的表达式 as 变量：
#    具体的事1
#    具体的事2
#    具体的事3

# 4.上下文管理器协议：
#    （1）__enter__方法：with中的代码执行【之前】调用，其返回值就会赋值给as后的变量
#    （2）__exit__方法：with中的代码执行【结束后】调用（无论是with中是否出现异常都会调用）


# 定义一个Person类,让其实例对象遵循：上下文管理器协议
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def speak(self):
        print(f"我叫{self.name},年龄是{self.age}")

    def __enter__(self):
        print("-----我是进入的逻辑-----")
        return self  # 注意接收__enter__的返回值

    # 当with中的代码发生异常时，__exit__方法的返回值规则如下：
    #    返回为“真”：表示异常【已经】被处理，异常【不会】被继续抛出
    #    返回为“假”：表示异常【没有】被处理，异常【会】被继续抛出
    def __exit__(self, exc_type, exc, tb):
        print("-----我是离开的逻辑-----")
        print(exc_type)  # 异常类型
        print(exc)  # 异常对象
        print(tb)  # 异常追踪信息
        return True  # 终端控制台不想看到报错


# 1.计算with后面的表达式，得到一个【上下文管理器】
# 2.调用【上下文管理器】的__enter__()方法，并将其返回值赋值给as后面的变量
# 3.执行with所管理的代码
# 4.无论with中的代码，是正常结束，还是发生异常，都会自动调用【上下文管理器】的__exit__方法

with Person("张三", 18) as p1:
    p1.speak()
