# 限制传参方式(实际开发几乎无用)
# '/'前面只能用位置参数，'*'后面只能用关键字参数，二者同时出现时，'/'要在'*'的前面
def greet(name, /, gender, *, age, height):
    print(f'我叫{name}，性别{gender},年龄是{age},身高是{height}cm')


greet('zyh', '男', height=183, age=18)
