# 字典（dict）·循环遍历
# 字典不能使用while循环，但可以使用for循环
d1 = {'张三': 66, '李四': 77, '王五': 88}
for key in d1:
    print(f'{key}的成绩是{d1[key]}')
# 直接遍历字典
for key in d1.keys():
    print(f'{key}的成绩是{d1[key]}')
# 直接遍历字典中的key
