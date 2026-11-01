# 函数返回值（函数执行完毕后，将执行结果返回给调用者，执行结果被称为返回值）
# 定义一个add函数
def add(n1, n2):
    print(f'有两个值分别为{n1}，{n2},相加结果为{n1 + n2}')
    return n1 + n2  # answer = n1 + n2 \n return answer


# 用result变量接收add返回值
# return关键字：return会！结束！函数执行，并将return的结果作为返回值）
result = add(100, 200)
print(result)


# 无定义后两行时，result=add(100,200)此时result接收为None
def add(n1, n2):
    print(f'有两个值分别为{n1}，{n2},相加结果为{n1 + n2}')


result = add(100, 200)
print(result)
# print函数没有返回值