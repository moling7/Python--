# Python中操作文件的标准流程：
# 1.创建【文件对象】
# 2.操作文件（读取，写入等）
# 3.关闭文件

# 文件操作的核心————open函数：它可以打开或创建文件，且支持多种操作模式，返回值是【文件对象】
# open函数最常用的三个参数如下：
# 1.file：要操作的文件路径
# 2.mode：文件的打开模式
#    r：读取（默认值）
#    w：写入，并先截断文件
#    x：排他性创建，如果文件已存在，则创建失败
#    a：打开文件用于写入，如果文件存在，则在文件末尾追加内容
#    b：二进制模式
#    t：文本模式（默认值）
#    +：打开用于更新（读取与写入）
# 3.encoding：字符编码

# 读取操作一：使用【文件对象】的read方法，读取文件中的内容
# read 方法说明：
# 1.read(size)中的size是可选参数。
#     （1）若不传递size参数，表示：读取文件中的所有内容（注意内存占用）
#     （2）若传递了size参数，表示：读取文件中指定个数的字符，或指定大小的字节
# 2.read会从上一次read的位置继续读取（指针思想），若到达文件末尾后继续读取，将返回空字符串

# 第一步：创建【文件对象】
# file = open(file='a.txt', mode='rt', encoding='utf-8')#file，mode不一定要写为关键字参数
file = open("a.txt", "rt", encoding="utf-8")
# 文件路径使用反斜杠会与其他操作冲突，将反斜杠改为正斜杠解决兼容问题

# 第二步：操作文件（读取，写入等）

# 多次调用read读取文件
# result1 = file.read(7)
# result2 = file.read(17)
# result3 = file.read(6)
# result4 = file.read(19)
# result5 = file.read()
# print(result1, end="")
# print(result2, end="")
# print(result3, end="")
# print(result4, end="")
# print(result5, end="")

# 使用循环读取文件（省内存）
while True:
    result = file.read(11)
    if result == "":
        break
    print(result, end="")

# 第三步：关闭文件
file.close()  # 不关闭文件会一直占用内存，而且无法对该文件进行操作

print("*" * 20)

# 读取操作二：使用文件对象的 readline 方法，读取文件中的一行
# readline 方法说明：
# 1.readline(size)中的size是可选参数
#    （1）若不传递size参数，表示：读取当前这一行所有的内容
#    （2）若传递了size参数，表示：表示读取当前行时，最多能读取的字符数，或字节数（size不是行数）
# 2.readline方法，也是从上一次位置继续读取，若达到文件末尾处继续读取，也是返回空字符串

# 第一步：创建【文件对象】
file = open("a.txt", "rt", encoding="utf-8")

# 第二步：操作文件（读取，写入等）
print()
# r1 = file.readline()
# r2 = file.readline()
# r3 = file.readline()
# r4 = file.readline()
# r5 = file.readline()
# r6 = file.readline()
# print(r1.strip())  # .strip后缀去除字符串中字符，若无参数则去除两端空格和、n
# print(r2.strip())
# print(r3.strip())
# print(r4.strip())
# print(r5.strip())
# print(r6.strip())

# 通过循环配合readline读取
while True:
    line = file.readline()
    if line == "":
        break
    print(line, end="")

# 第三步：关闭文件
file.close()

# 读取操作三：使用for循环直接遍历文件对象
# 第一步：创建【文件对象】
file = open("a.txt", "rt", encoding="utf-8")

# 第二步：操作文件（读取，写入等）
print()
for line in file:
    print(line, end="")

# 第三步：关闭文件
file.close()

# 读写操作四：使用文件对象的readline方法，一次性按行读完，返回一个列表
# readlines 方法说明：
# 1.readlines(hint)中的hint是可选参数
#    （1）若不传递hint参数，表示：读取当前文件的所有行
#    （2）若传递了hint参数，表示：期望读取的【字符个数 或 字节数的上限】（hint不是行数）
# 2.注意：由于realines是一次性读取文件的所有内容，所以不适合读取体积较大的文件

# 第一步：创建【文件对象】
file = open("a.txt", "rt", encoding="utf-8")

# 第二步：操作文件（读取，写入等）
print()
r = file.readlines()
print(r)

# 第三步：关闭文件
file.close()

# 最佳实践：使用with上下文管理器，结合for循环遍历，逐行读取文件(能够自动关闭文件，不用手动关闭)
with open("a.txt", "rt", encoding="utf-8") as file:
    r1 = file.read()
    print(r1)
