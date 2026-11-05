import os, time
from threading import get_native_id, Thread, RLock


def speak(lock):
    for _ in range(5):
        with lock:
            print(f"我在说话,进程pid是{os.getpid()},线程编号是{get_native_id()}")
        time.sleep(1)


def study(lock):
    for _ in range(5):
        with lock:
            print(f"我在学习,进程pid是{os.getpid()},线程编号是{get_native_id()}")
        time.sleep(1)


if __name__ == "__main__":
    print("------start------进程pid是{os.getpid()},线程编号是{get_native_id()}")
    lock = RLock()
    # Thread的参数：
    #     group：默认值为None（应当始终为None）
    #     target：子进程要执行的可调用对象，默认值为None
    #     name：线程名称，默认为None，如果设置为None，Python会自动分配名字
    #     args：给target传的位置参数（元组）
    #     kwargs：给target传的关键字参数（字典）
    #     daemon：标记进程是否为守护进程，取值为布尔值（默认为None，表示从创建方进程进行）
    # 使用Thread创建线程对象
    p1 = Thread(target=speak, args=(lock,))
    p2 = Thread(target=study, args=(lock,))
    p1.start()
    p2.start()
    p1.join()
    p2.join()
    print("-------end------=")
