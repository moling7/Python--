# 字符串的格式化输出
# 写法一：直接加+号添加文本（字符串只能与字符串拼接（较为麻烦））
name = '墨灵'
gender = '男'
weight = 60.8
age = 18
print('我叫' + name, ',性别是' + gender)
# 写法二：占位符（占位符为%加上s,f,i等格式英文首字母，%s为万能的，将其余变量均看为字符串，%d为占位十进制的整数，无法进行四舍五入，直接舍弃小数点后位数）
info = '我叫%s，我是%s生，体重是%fkg，年龄是%i岁' % (name, gender, weight, age)
print(info)
# 写法三（最简洁）：使用f—string（注意括号为大括号）
info = f'我叫{name}，我是{gender}生，体重是{weight}kg，年龄是{age}岁'
print(info)