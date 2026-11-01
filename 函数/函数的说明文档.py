# 函数·说明文档
# 说明文档：写在函数里的文字说明，用来描述函数的功能，需要哪些参数，返回什么结果。
# 当在定义中用三对双引号时，可在后续调用时查看说明（鼠标悬停查看（如下方鼠标选停在add上））
def add(n1, n2):
    """对括号中的两数进行相加"""
    print(f'{n1}，{n2},{n1 + n2}')
    return n1 + n2


result = add(100, 200)
print(result)


# 对说明进行详细描写
def add(n1, n2):
    """
    对两个参数进行相加
    :param n1:第一个数
    :param n2:第二个数
    :return: 两数相加的结果
    """
    print(f'{n1}，{n2},{n1 + n2}')
    return n1 + n2


result = add(100, 200)
print(result)