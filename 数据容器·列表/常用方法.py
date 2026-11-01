# 列表（list）·常用方法     ！所有的列表方法都只作用于当前层，不深入里层 ！
# 列表.index(值）    （调用时需要传入一个具体值）
# 作用：查找指定元素在列表中第一次出现的下标（具有返回值,返回值为元素下标）
fruits = [10, 20, 20, 30, 40]
fruits.index(20)  # 若有里层列表，index不会深入到里层列表
print(fruits.index(20))
# 列表.count(值)
# 作用：统计某个元素在列表中出现的次数（具有返回值，返回值为元素出现的次数）
fruits = [10, 20, 20, 30, 40]
result = fruits.count(20)  # 当count编写不存在的值，会返回一个0，不会报错
print(result)
# 列表.reverse()
# 作用：反转列表（会改变原列表），无需参数（不需要返回值，所以它的返回值是无）（里层列表中的数不会反转）
fruits = [10, 20, 20, 30, 40]
fruits.reverse()
print(fruits)
# 列表.sort(reverse=布尔值)    （可以接收一个reverse参数，但并不一定要传入，传入后得到布尔值）
# 对列表进行排序（从小到大，会改变原来列表）   （改变原列表，也不需要返回值，返回值也是无）
fruits = [10, 20, 77, 8, 22, 33, 20, 30, 40]
fruits.sort()  # 括号内不输入时，进行排序，默认为fruits.sort(reverse=False)
print(fruits)
# 若想要从大到小，则再用reverse()进行一次翻转
# 语法：fruits.sort(reverse=True)
fruits.sort(reverse=True)
print(fruits)
# 注意：若列表里有字符串也有数字，排列时会报错
# 若全为字符串，则按照Unicode编码进行排序，从左往右的字一个一个看