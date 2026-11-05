import os, time
from threading import get_native_id, Thread, RLock


class SpeakThread(Thread):
    def __init__(self, lock, **kwargs):
        super().__init__(**kwargs)
        self.lock = lock

    def run(self):
        for _ in range(5):
            with self.lock:
                print(f"我在说话,进程pid是{os.getpid()},线程编号是{get_native_id()}")
            time.sleep(1)


class StudyThread(Thread):
    def __init__(self, lock, **kwargs):
        super().__init__(**kwargs)
        self.lock = lock

    def run(self):
        for _ in range(5):
            with self.lock:
                print(f"我在学习,进程pid是{os.getpid()},线程编号是{get_native_id()}")
            time.sleep(1)


if __name__ == "__main__":
    print("------start------进程pid是{os.getpid()},线程编号是{get_native_id()}")
    lock = RLock()
    # 继承Thread创建线程对象
    p1 = SpeakThread(
        lock,
    )
    p2 = StudyThread(
        lock,
    )
    p1.start()
    p2.start()
    p1.join()
    p2.join()
    print("-------end------=")
