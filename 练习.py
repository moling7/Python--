import os
import time
from multiprocessing import Process


def speak():
    for _ in range(10):
        print("好好", end="")
        print("学习", end="")
        print("天天", end="")
        print("向上")
        time.sleep(1)


def study():
    for _ in range(10):
        print("A", end="")
        print("B", end="")
        print("C", end="")
        print("D")
        time.sleep(1)


if __name__ == "__main__":
    print("这是主进程的【第一行】打印")
    p1 = Process(target=speak)
    p2 = Process(target=study)
    p1.start()
    p2.start()
    print("这是主进程的【最后一行】打印")
