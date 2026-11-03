# import time

# open函数最常用的三个参数如下：
# 1.file：要操作的文件路径
# 2.mode：文件的打开模式
# 主模式：    r：读取（默认值）
#            w：写入，并先截断文件(清空原文档)
#            x：排他性创建，如果文件已存在，则创建失败
#            a：打开文件用于写入，如果文件存在，则在文件末尾追加内容
# 修饰符：    b：二进制模式
#            t：文本模式（默认值）
#            +：打开用于更新（读取与写入）
# 3.encoding：字符编码

# 测试 w 模式
# with open('b.txt','wt',encoding='utf-8') as file:
#    file.write('Hello')

# 测试 x 模式
# with open("b.txt", "xt", encoding="utf-8") as file:
#    file.write("Hello")

# 测试 a 模式
# with open("b.txt", "at", encoding="utf-8") as file:
#    file.write("你好")

# 在Python中写入文件时，并不是每一次写就立刻落盘，而是：先写到“缓冲区”里
# with open("b.txt", "wt", encoding="utf-8") as file:
#     file.write("Hello")
#     file.write("Hello")  # 写入缓冲区，并不会先打印前两个Hello
#     # 写入file.flush()可以将缓冲区中的东西直接到写入文件里1（等待后打印后两个Hello）
#     time.sleep(10000)
#     file.write("Hello")
#     file.write("Hello")

# 测试rt+
# with open("b.txt", "rt+", encoding="utf-8") as file:
#     #seek(offset，whence)方法：用于改变文件对象指针的位置，参数说明如下：
#     #    offset：偏移量（【字节】不是【字符】），要移动多少距离
#     #    whence：参考点，从哪里开始计算偏移，有三种取值：
#     #        0：从文件开头计算（默认值）
#     #        1：从当前位置计算
#     #        2：从末尾开始计算
#     #    注意：文本模式下，不要随意去定位中文字符的位置，否则可能会破坏文件编码
#     file.seek(0,2)
#     file.write("Hello")

# 测试wt+
# with open("b.txt", "wt+", encoding="utf-8") as file:
#     file.write("Hello")  # 写完后指针在最后，后面没有东西，读出是空
#     result = file.read()  # 使用file.seek(0)能继续读取
#     print(result)

# 测试xt+
# with open("b.txt", "xt+", encoding="utf-8") as file:
#     file.write("Hello")
#     result = file.read()
#     print(result)

# 测试at+
# with open("b.txt", "at+", encoding="utf-8") as file:
#     file.write("Hello")
#     file.seek(0,2)
#     result = file.read()
#     print(result)
