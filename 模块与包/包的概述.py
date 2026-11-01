# 包的概述
# 1.在Python中【包含__init__.py文件夹】就是一个包（Package）
# 2.我们通常会把【某个特定功能的所有模块】放入一个包里
# 3.使用包可以进一步提升代码的可维护性、可复用性，便于管理大型项目

# 包与模块的关系
# 1.一个模块就是一个.py文件，包是用来“管理”模块的目录（文件夹）
# 2.一个包中可以有多个模块，也可以有多个子包

# 包的分类
# Python中的包分为三类：标准库包，自定义包，第三方包

# 包命名注意点：
# 1.要符合标识符命名规范
# 2.包名区分大小写（建议全用小写字母）
# 3.不要与标准库包同名

# trade为包名，order，pay是其中的模块
# 1.import 包名.模块名
# import trade.order
# import trade.pay
# trade.pay.wechat_pay()
# 2.import 包名.模块名 as 别名
# import trade.order as dd
# import trade.pay as zf
# zf.wechat_pay()
# 3.from 包名.模块名 import 具体内容1，具体内容2，······
# 4.from 包名.模块名 import 具体内容1 as别名，······
# 5.from 包名.模块名 import *
# 6.from 包名 import 模块名
# 7.from 包名 import 模块名 as 别名
# 关于__init__.py文件
# 1.__init__.py是包的初始化文件，包在被导入时，__init__.py会被自动调用
# 2.__init__.py中可以编写一些包的初始化逻辑
# 3.__init__.py中所定义的内容，会被【from 包名 import *】形式全部引入
# 4.__init__.py中也可以使用__all__来控制包中的哪些模块能被【from 包名 import *】引入
# 8.from 包名 import *
# 9.import 包名
# 包内可套娃（包内子包）
