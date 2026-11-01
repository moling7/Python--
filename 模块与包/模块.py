# 模块概述：
# 1.在Python中，一个.py文件就是一个模块（Module）
# 2.模块中可以包含：变量、函数、类等很多内容
# 3.通常把能实现某一特定功能的代码，集中在一个模块中（模块就类似于一个工具箱）
# 4.模块可以提高代码的可维护性与可复用性，还可以避免命名冲突

# 模块的分类
# Python中的模块分为三类，分别是：标准库模块，自定义模块，第三方模块

# 模块命名注意点：
# 1.要符合标识符命名规则
# 2.模块名（.py文件名）区分大小写
# 3.不要与标准库模块同名（一旦同名，Python会优先引入标准库模块）

# 常见的模块导入方式：
# 1.import 模块名

# 2.import 模块名 as 别名（对原模块名进行修改）

# 3.from 模块名 import 具体内容1、具体内容2、······

# 4.from 模块名 import 具体内容1 as 别名1，具体内容2 as 别名2，······

# 5.from 模块名 import *（不推荐，与第一种不同，第一种是间接引入，第二种是直接引入）

# 关于__all__
# 在pyhton模块中，可以通过__all__来控制【from 模块 import *】能导入哪些内容
# __all__的值：列表或者元组（内为字符串形式）

# 关于__name__
# __name__是每个Python模块（.py文件）都拥有的一个内置变量
# 它的具体值取决于模块的运行方式：
# 1.作为主程序直接运行：__name__的值是__main__
# 2.作为模块被导入到其他程序中运行：__name__的模块的文件名（不带.py）
# 3.有一些标注库模块是通过C语言实现的，这些用C语言实现的模块，又叫做【内置模块】

import copy  # 浅拷贝，深拷贝
import os  # 操作系统相关操作（文件，文件夹，路径系统层面操作）
import random  # 随机数相关（生成随机数，随机选择，洗牌）

# print(copy.__file__)
# print(os.__file__)
# print(random.__file__)
# 以下这些模块为内置模块(无法看到具体实现，也不能用__file__属性)
import time  # 时间相关操作（获取时间、延时、格式化时间等）
import math  # 数学相关（开平方，取绝对值等）
import sys  # Python解释器相关操作

# 创建一个文件夹
# os.mkdir()

# 随机选择一个人
# names=['张三','李四','王五','赵六']
# result=random.choice(names)#生成一个新的
# print(result)

# 洗牌
# names=['张三','李四','王五','赵六']
# random.shuffle(names)#操作原来的
# print(names)

# 休眠（过两秒之后打印ok）
# time.sleep(2)
# print('ok')

# 获取当前时间(%H、%M、%S表示精确时间，%H表24小时，%I表示12小时)
# t1=time.strftime('%H:%M:%S')
# t2=time.strftime('%P %I:%M:%S')#%P 查看为AM或为PM
# print(t1)
# print(t2)

# 开平方
# print(int(math.sqrt(4)))

# 取绝对值
# print(math.fabs(-666))

# 获取当前Python解释器版本
# print(sys.version)
