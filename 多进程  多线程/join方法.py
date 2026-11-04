# join方法的作用：阻塞当前进程，等join前面的进程执行完，再继续往下执行
# join（timeout），其中timeout是可选参数，表示等多久，单位是秒

# 注意点：
#   1.p.join()不是让进程p等而是让“执行join代码的那个进程”去等，等的是p这个进程
#   2.当达到了timeout所指定的时间后，进程并不会终止，只是“不再等”了
#   3.join必须在start之后
import os
import time
from multiprocessing import Process


def speak():
    for _ in range(10):
        print(f"我在说话,进程pid是{os.getpid},我的父进程是{os.getppid}")
        time.sleep(1)


def study():
    for _ in range(15):
        print(f"我在学习,进程pid是{os.getpid},我的父进程是{os.getppid}")
        time.sleep(1)


if __name__ == "__main__":
    print("这是主进程的【第一行】打印")
    p1 = Process(target=speak)
    p2 = Process(target=study)
    p1.start()
    p2.start()
    # 让主进程等p1进程执行完毕后，主进程再继续执行
    p1.join()
    # 让主进程等p2进程执行完毕后，主进程再继续执行
    p2.join()
    print("这是主进程的【最后一行】打印")
