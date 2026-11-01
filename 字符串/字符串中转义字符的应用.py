# 字符串中转义字符的应用（使特殊字符在字符串中可以应用）
# 使用\'来输出'(其他标点符号同理可知)
massage = '三角洲策划是个\'sb\''
print(massage)
# 使用\\\'来输出\'
massage = '三角洲策划是个\\\'sb\\\''
print(massage)
# 使用\n进行换行
print('请注册你的姓名\n学校\n班级')
# 使用\b删除前一个字符
print('halloo\b')
# 使用\r使光标回到本行开头，覆盖输出
print('67%\r68%')
# 使用\t表示水平制表位（使光标移动到下一制表符（pycharm默认四位为一个制表符,中间用空格补全,其他系统会有不同））
# 在print的括号中结尾加上.expandtabs(),括号中填写数字表示修改占位符位数，可修改任意环境
print(123412341234)
print('ab\tcd')
print('abc\td')
print('abcd\ta')