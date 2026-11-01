# 元组的循环遍历
t1 = (17, 26, 53, 17, 37, 17, 28)
# while的循环遍历
index = 0
while index < len(t1):
    print(t1[index])
    index += 1
# for的循环遍历
for item in t1:
    print(item)  # 其余两种方法可见列表的for循环遍历