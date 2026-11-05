import os, time
from threading import get_native_id, Thread


def speak():
    for _ in range(5):
        print(f"我在说话,进程pid是{os.getpid()},线程编号是{get_native_id()}")
        time.sleep(1)


def study():
    for _ in range(5):
        print(f"我在学习,进程pid是{os.getpid()},线程编号是{get_native_id()}")
        time.sleep(1)


if __name__ == "__main__":
    print("------start------进程pid是{os.getpid()},线程编号是{get_native_id()}")
    p1 = Thread(target=speak)
    p2 = Thread(target=study)
    p1.start()
    p2.start()
    print("-------end------=")
