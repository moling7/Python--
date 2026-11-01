# 循环（while循环，for循环）
# while循环（条件驱动循环，条件为Tuer就循环）
n = 1
while n <= 7:
    print('我喜欢WuWanQi')
    n += 1
print(f'此时的n={n}')
# 使用案例（密室逃脱）
print('你现在进入了一间密室，必须回答问题，才能够离开密室。')
riddle = '你是什么人？'
answer = '你的心上人'
guess = ''
while guess != answer:
    guess = input('你是什么人？')  # 以此行代码取代原来guess所表示的空字符串
    if guess == answer:
        print('恭喜你回答正确，你现在可以离开密室了。')
    else:
        print('回答错误，请重新回答')
# for循环（迭代驱动循环，遍历条件中的每一项）
# 注意：循环中变量不可再变，不然会形成死循环
for n in range(7):  # range(10)为缩写，全写为range(0，10)，区间为[0,10),in后也可为字符串，一个个取出
    print('我喜欢wuwanqi', n)
# 循环案例
# 加密代码
text = input('请输入加密文本')  # 成爰步皕琩为加密文本！！！！！！
secret = ''
for t in text:
    secret += chr(ord(t) + 1)
print(secret)
# 解密代码
secret = input('请输入解密文本')  # 戒爲歧皗琫为解密代码！！！！！！！
text = ''
for s in secret:
    text += chr(ord(s) - 1)
print(text)