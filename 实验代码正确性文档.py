s1={10,20,30,40,50}
s2=frozenset([100,200,300,400,500])
l1=[666,777,888]
t1=('hello world','你好','welcome to AnHui')
s3={11,22,33,s2}
s4={11,22,33,t1}#s1，l1，放在s2处时均会报错
print(s3)
print(s4)