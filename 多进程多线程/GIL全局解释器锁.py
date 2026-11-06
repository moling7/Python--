# GIL（Global Interpreter Lock）全局解释器锁：
# 1.GIL锁是CPython解释其中的一把互斥锁
# 2.GIL锁的作用：无论CPU有多少个核心，在某一时刻，只允许同一个进程的一个线程去执行Python代码

import sys, time

# 何时释放GIL锁：
# 1.主动释放（遇到I/O操作）
# 2.被迫释放（任务超时）

print(sys.getswitchinterval())
# CPython解释器中的多线程模型，本质上是并发，而不是并行（是快速切换，而不是同时进行）

# 为何要这么设计？————为了确保解释器级别的数据安全


# GIL锁和编码时使用的Lock和RLock不是一个东西
# Lock和RLock是业务层面的锁，目标是：让业务逻辑别出错
# RLock实例1：让打印是完整的
from threading import Thread, RLock


def show_infol1(lock):
    for _ in range(10):
        with lock:
            print("安", end="")
            print("徽", end="")
            print(
                "安",
            )


def show_infol2(lock):
    for _ in range(10):
        with lock:
            print("an", end="")
            print("hui", end="")
            print(
                "an",
            )


if __name__ == "__main__":
    lock = RLock()
    t1 = Thread(target=show_infol1, args=(lock,))
    t2 = Thread(target=show_infol2, args=(lock,))
    t1.start()
    t2.start()

# RLock实例2：不要让两个窗口卖出同一张票
from threading import current_thread

current = 1


def sale(lock):
    global current
    while True:
        with lock:
            if current <= 20:
                print(f"{current_thread().name}出售了第{current}张票")
                current += 1
            else:
                print("票已售空")
                break
        time.sleep(0.3)


if __name__ == "__main__":
    lock = RLock()
    t1 = Thread(target=sale, name="窗口1", args=(lock,))
    t2 = Thread(target=sale, name="窗口2", args=(lock,))
    t3 = Thread(target=sale, name="窗口3", args=(lock,))
    t1.start()
    t2.start()
    t3.start()
