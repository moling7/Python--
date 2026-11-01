# 函数的嵌套调用
def a(name, msg):
    print(f'我叫{name},我想说：')
    b(msg)
    print('我想说的话说完了')


def b(msg):
    print('---------')
    print(f'{msg}')
    print('---------')


a('ml', 'hello')


# 同一个嵌套函数的不同用法
def b(msg):
    print('---------')
    print(f'{msg}')
    print('---------')


def a(name, msg):
    print(f'我叫{name},我想说：')
    b(msg)
    print('我想说的话说完了')


a('ml', 'hello')