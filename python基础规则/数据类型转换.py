# 数据类型转换
# str()将括号内文本转换为字符
result = str(18)
print(type(result), result)
# int()转换整型（会将小数转化为整数，丢弃小数，“且使用小数时两边不可加引号”，括号内只能为数字，且数字间不能有空格）
result1 = int(15.7)
result2 = int('56')
result3 = int('    56     ')
result4 = int(54)
print(type(result1), result1)
print(type(result2), result2)
print(type(result3), result3)
print(type(result4), result4)
# float()转换成浮点型,规则与int类似
result1 = float(15.7)
result2 = float('27.3')
result3 = float('    74.3     ')
result4 = float(54)
print(type(result1), result1)
print(type(result2), result2)
print(type(result3), result3)
print(type(result4), result4)
# 布尔类型转换：在Python中除0外的任何数，进行布尔转换时均为True，除空字符串的其余字符串均显示True
print(bool(0), bool(1), bool(56))
# 字符串方法：.upper()将字符串转换为大写
