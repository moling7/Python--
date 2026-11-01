# 异常传递机制
# 1.如果异常没有被当前模块所捕获处理，那该异常就会沿着调用链，逐层传递给其调用者
# 2.如果所有调用者，都没有捕获该异常，那最终程序将因【未处理异常】而意外终止
def test1():
    print("********test1开始********")  # try:       (不同处理方式结果不同)
    result = "100" + 100  #    result = "100" + 100
    print("********test1结2********")  # except Exception as e:
    #     print(f"程序异常：{e}")


def test2():
    print("********test2开始********")
    test1()
    print("********test2结束********")


def test3():
    print("********test3开始********")
    test2()
    print("********test3结束********")


try:
    test3()
except Exception as e:
    print(f"程序异常：{e}")
# 异常处理较早，对后续代码的影响较少
