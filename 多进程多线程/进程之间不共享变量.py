# 进程之间是不共享内存的，因此也不共享变量
from multiprocessing import Process

num = 100
names = []
print('hello')


def test1():
    global num, names
    num += 10
    names.append("张三")
    print(f"我是test1进程,操作之后的num是{num},操作之后的names是{names}")


def test2():
    global num, names
    num -= 10
    names.append("李四")
    print(f"我是test2进程,操作之后的num是{num},操作之后的names是{names}")


if __name__ == "__main__":
    print("主进程中【第一行】代码")
    p1 = Process(target=test1)
    p2 = Process(target=test2)
    p1.start()
    p2.start()
    p1.join()
    p2.join()
    print("主进程的【最后一行】代码", num)
# 有一部分东西是天然跨进程的
