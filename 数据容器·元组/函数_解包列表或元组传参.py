# 函数_解包列表或元组传参
# 定义函数时，使用＊args（不一定非要用＊args，例如＊data也可），将收到的多个参数打包成一个元组
def test(*args):  # 定义函数时，使用＊进行打包
    print(f'大家好，我是test函数，我收到的参数是{args}，参数的类型是{type(args)}')


list = [15, 28, 38, 29, 29]
tuple = ('你好', 'hello world', '尚硅谷', 'Java')
test(list)
test(tuple)  # 所得到的类型为元组（tuple）
# 调用函数时，使用＊进行解包
test(*list)  # 此写法相当于：test(15,28,38,29,29)
test(*tuple)  # 此写法相当于：test('你好','hello world','尚硅谷','Java')
