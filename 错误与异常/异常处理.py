# 一.为什么要进行数据处理？
# 程序运行过程中出现的异常，如果得不到处理，程序就会立即崩溃，后续代码不会执行
# 异常处理不是让异常消失
print("欢迎使用本程序")
a = int(input("请输入第一个数"))
b = int(input("请输入第二个数"))
result = a / b
print(f"两数相除的结果是{result}")
print("*" * 5 + "我是后续的其他逻辑1" + "*" * 5)
print("*" * 5 + "我是后续的其他逻辑2" + "*" * 5)

# 二.异常处理（初级）：
# 1.将可能出现异常的代码放在 try 中，出现异常后的处理代码放在 except 中
# 2.如果 try 代码中出现了异常，那 try 中的后续代码将不会执行，并自动跳转到 except 中处理异常
# 3.如果 try 代码中没有异常，那 except 中的代码就不会执行
# 4.无论是否发生异常，try-except 后面的代码都会继续执行
# 5.直接写 except 会捕获到 Python 中所有的异常————实际开发中不推荐这样做
print("欢迎使用本程序")
try:
    a = int(input("请输入第一个数"))
    b = int(input("请输入第二个数"))
    result = a / b
    print(f"{a}除以{b}的结果是{result}")
except:
    print("抱歉，程序出现了异常")
print("*" * 5 + "我是后续的其他逻辑1" + "*" * 5)
print("*" * 5 + "我是后续的其他逻辑2" + "*" * 5)

# 三.异常处理（捕获指定类型的异常）
print("欢迎使用本程序")
try:
    a = int(input("请输入第一个数"))
    b = int(input("请输入第二个数"))
    result = a / b
    print(f"{a}除以{b}的结果是{result}")
except ZeroDivisionError:
    print("程序异常:0不能作为除数")
except ValueError:
    print('程序异常：您输入的必须为除数')    
print("*" * 5 + "我是后续的其他逻辑1" + "*" * 5)
print("*" * 5 + "我是后续的其他逻辑2" + "*" * 5)

# 4.验证异常类之间的继承关系
print(issubclass(ZeroDivisionError, ValueError))
print(issubclass(ZeroDivisionError, Exception))
print(issubclass(ValueError,Exception))
print(issubclass(KeyboardInterrupt,Exception))

# 5.多个 except 从上往下匹配，匹配成功后不再向下匹配
print("欢迎使用本程序")
try:
    a = int(input("请输入第一个数"))
    b = int(input("请输入第二个数"))
    result = a / b
    print(f"{a}除以{b}的结果是{result}")
except ZeroDivisionError:
    print("程序异常:0不能作为除数")
except ValueError:
    print("程序异常：您输入的必须为除数")
except Exception:  # 所有程序异常的父类，当不知道是什么异常的时候使用
    print("程序异常")
print("*" * 5 + "我是后续的其他逻辑1" + "*" * 5)
print("*" * 5 + "我是后续的其他逻辑2" + "*" * 5)

#6.获取异常的具体信息
print('欢迎使用本程序！')
try:
    a=int(input('请输入第一个数：'))
    b=int(input('请输入第二个数：'))
    #print(x)
    result=a/b
    print(f'{a}除以{b}的结果是:{result}')
except ZeroDivisionError:
    print('程序异常，零不能作为除数')
except ValueError:
    print('程序异常，您输入的结果必须是数字')
except Exception as e: #上面的异常报错也可用 as e 查看e的各项属性
    print(f'程序出现异常,异常信息为{e}')
    print(f'程序出现异常,异常类型为{type(e)}')
    print(f'程序出现异常,异常参数为{e.args}')
    print(f'程序出现异常,异常文件为{e.__traceback__.tb_frame.f_code.co_filename}')
#   import traceback  此用法能够将控制台报错内容呈现(回溯异常)
#   print(traceback.format_exc())   查看报错，需要进行打印
    print(f'程序出现异常,异常具体行数为{e.__traceback__.tb_lineno}')
print('我是后续逻辑1--------')
print('我是后续逻辑2--------')

#7.一个except也可以捕获各种异常
print('欢迎使用本程序！')
try:
    a=int(input('请输入第一个数：'))
    b=int(input('请输入第二个数：'))
    result=a/b
    print(f'{a}除以{b}的结果是:{result}')
except (ZeroDivisionError,ValueError,Exception) as e:
    if type(e)==ZeroDivisionError:#或者使用isinstance(e,ZeroDivisionError)也可
        print('程序错误,0不能作为除数')
    elif type(e)==ValueError:
        print('程序错误，输入应为数字')
    else:
        print(f'程序错误,异常信息为{e}')        
print('我是后续逻辑1---------')
print('我是后续逻辑2---------')

#8.异常处理的完整写法
#(1)try:尝试去做可能出现异常的事
#(2)except：出现异常时的处理（出现异常时的补救）
#(3)else：如果一切顺利时（没有异常出现）要做的事
#(4)finally：无论有没有异常，都要做的事
print('欢迎使用本程序！')
try:
    a=int(input('请输入第一个数：'))
    b=int(input('请输入第二个数：'))
    result=a/b
    print(f'{a}除以{b}的结果是:{result}')
except (ZeroDivisionError,ValueError,Exception) as e:
    if type(e)==ZeroDivisionError:#或者使用isinstance(e,ZeroDivisionError)也可
        print('程序错误,0不能作为除数')
    elif type(e)==ValueError:
        print('程序错误，输入应为数字')
    else:
        print(f'程序错误,异常信息为{e}') 
else:
    print('挺好的,try中的代码没有异常')   
finally:
    print('无论有没有异常，我的计算都结束了')                
print('我是后续逻辑1----------')
print('我是后续逻辑2----------')