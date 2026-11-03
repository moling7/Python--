import os

# 1.os.mkdir(path):创建“单级”目录（如果目录已经存在，则会抛出异常）
# os.mkdir('D:/demo')

# 2.os.makedirs(path)：创建“多级”目录（如果路径中的所有目录都已经存在，则会抛出异常）
# os.makedirs('D:/demo/aa/bb')

# 3.os.rmdir(path):删除空目录（如果目录不存在，或目录非空，都会抛出异常）
# os.rmdir('D:/demo/aa/bb')

# 4.os.removedirs(path):递归删除空目录，在成功删除末尾一级目录后，会“向上”尝试把父级目录也删除（直到父目录不是空目录）
# os.removedirs('D:/demo/aa/bb')

# 5.os.path.exists(path)；判断路径是否存在（文件/目录都算）
# os.path.exists("D:/demo/aa/bb") # 有返回值，返回值可以用布尔值进行接收打印

# 6.os.path.isdir(path):用于判断路径，具体规则如下：
# 1.路径不存在===================>>返回False
# 2.路径存在，但指向的是文件======>>返回False
# 3.路径存在，并且是目录==========>>返回True
# result=os.path.isdir("D:/demo/aa/bb")
# print(result)

# 7.os.path.isfile(path):判断是否为文件
# result=os.path.isfile("D:/demo/aa/bb")
# print(result)

# 8.os.scandir(path)：扫描指定目录
# result = os.scandir("D:/demo")
# for item in result:
#     print(item)  # 若不想要旁边的符号，可以调用 .name 属性

# 9.os.walk(path)：按层级，递归地遍历指定目录下，所有的子目录和文件
# result = os.walk("D:/demo")
# for item in result:
#     print(item)

# import shutil # 引入删除操作模块

# # 危险操作：删除有内容的目录
# shutil.rmtree("D:/demo")
