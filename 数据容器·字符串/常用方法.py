# 字符串(str)的常用方法
# 1.index方法：获取指定字符在字符串中第一次出现的下标 （同之前）
# find方法与其相同，但若未找到，index会报错，find则会返回-1
# 两者的参数相同，第一个参数是所要查找的字符串，第二个参数是从下表为几的字符开始，第三个参数是结束字符位置下标

# 2.split方法：将字符串按照指定字符进行分隔，并返回一个列表
# 若使用不在字符串中的字符进行分隔，仍为原字符串，且不报错
msg = "welcome@to@anhui"
result = msg.split("@")
print(result)  # 分割字符不会出现在结果列表中

# 3.replace方法：将字符串中的某个字符串片段替换成目标字符串（不修改原字符串，返回新字符串）
msg = "welcome@to@anhui"
result = msg.replace("@", " ")
print(result)
# 4.count方法：统计指定字符在字符串中出现的次数

# 5.strip方法：从某一字符串中删除指定字符串中的任意字符（不修改原字符串）
# 规则：从字符串的两端开始删除，直到遇到第一个不在指定字符串中的字符就停下
msg = "1342安72徽4231"  # 从左删一遍，从右再删一遍
result = msg.strip("1234")
print(result)

# 6.center方法：将字符串居中对齐
# 当center内参数大于字符串长度时，进行居中对齐，若小于，则为原字符串不变
msg = "welcome"
print(msg.center(20))
print(msg.center(20, "-"))
