import os

print(f"当前进程的pid是:{os.getpid()}")
print(f"当前进程的父进程pid是:{os.getppid()}")
# 上述查看进程代码时，结束进程就“死掉了”，可以引用time模块，用time.sleep延迟运行结束
