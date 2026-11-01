# ord()查看字符串所对应的Unicode编码
# chr()查看Unicode所对应的字符串编码     使用方式均与type查看格式相同
# 在进行字符串比较运算时，比较第一个字或者字母的Unicode编码大小（abc与abcde，前面字符串相同时，比较长度）
massage1 = 'abc'
massage2 = 'abcde'
massage3 = 'abc'
massage4 = '平芜尽处是春山'
massage5 = '行人更在春山外'
print(massage1 > massage2)
print(massage1 >= massage3)
print(massage1 < massage4)
print(massage4 > massage5)
print(massage4 != massage5)