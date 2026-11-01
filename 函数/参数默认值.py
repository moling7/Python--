# 参数默认值
def greet(name, gender, age, height, message='你好'):  # 此处message='你好'为参数默认值，当未输入时默认是'你好'，输入时被覆盖
    print(f'我叫{name}，性别{gender},年龄是{age},身高是{height}cm')
    print(f'我想说：“{message}”')


greet('zyh', '男', height=183, age=18)
greet('zyh', '男', 18, 183, 'hello')


# message可以输入，也可以不输入，可叫做“可选参数”
# 注意：默认参数必须在可选参数之后，其后参数也必须要带上默认值！！！！！！
# print底层设置了默认值，在结尾处有个默认参数'end=\n'