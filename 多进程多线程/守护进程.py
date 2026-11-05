import os
import time
from multiprocessing import Process

# 什么是守护进程？
#    1.一种“依附于主进程存在的子进程”，一旦主进程结束，他就会被自动终止
#    2.简言之：主流程一死，守护进程必跟着死

# 守护进程的使用场景：
#    1.后台监控类任务
#    2.日志/统计/采样 类任务
#    3.辅助型“陪跑任务”

# 注意点：
#   1.守护进程必须是子进程
#   2.主进程结束，守护进程也会随之结束
#   3.守护进程中，不允许在创建新的子进程
#   4.必须在start之前，start()之后，不能再设置daemor


def monitor():
    while True:
        try:
            with open("log.txt", "r", encoding="utf-8") as file:
                lines = sum(1 for _ in file)
        except FileNotFoundError:
            lines = 0
        print(f"我是【守护进程】,log.txt共有{lines}行")
        time.sleep(1)


def test():
    for index in range(10):
        print(f"我是test里的逻辑{index+1}")
        time.sleep(1)


if __name__ == "__main__":
    print(f"我是主进程{os.getpid()}中的第一行")
    p1 = Process(target=monitor, daemon=True)
    p2 = Process(target=test)
    p1.start()
    p2.start()
    # 向文件中写入数据
    with open("log.txt", "a", encoding="utf-8") as file:
        for index in range(10):
            file.write(f"安徽中医药{index+1}\n")  # 写在文件里，终端内看不到
            file.flush()
            time.sleep(1)
    p2.join()
    print(f"我是主进程{os.getpid()}中的【最后一行】")

