# 位置参数
# 函数定义时可以接收很多参数，但接收的参数并不一定要全部使用
def greet(name, gender, age, height):
    print(f'我叫{name}，性别{gender},年龄是{age},身高是{height}cm')


greet('zyh', '男', 18, 183)
# 关键字参数
# 关键字参数通过将形参=值的形式，将值传入所对应的位置，不受顺序影响
greet(gender='男', age=18, name='zyh', height=183)
# 位置参数与关键字参数可以进行混用
greet('zyh', '男', height=183, age=18)
# 注意：使用关键字参数时，位置参数需要在关键字参数前！！！！
