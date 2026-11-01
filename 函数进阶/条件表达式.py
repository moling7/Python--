# 表达式：执行后能得到一个值的代码片段（表达式最终会形成一个值，可以写在任何需要值的地方）
a1 = 3 + 4  # a1,a2为语句，不是表达式
a2 = "abc" * 3
print(a1, a2)
print(5 > 3)
int("y" in "python")
a3 = len("python")
# 条件表达式：根据条件的真假，在两个结果中选择一个结果的表达式（三元表达式）
age = input("请输入年龄：")
# 传统表达式
if int(age) >= 18:
    print("成年人")
else:
    print("未成年人")
# 条件表达式：值1 if 条件 else 值2（值1和值2处都只能是值或者值的表达式）
print("成年人" if int(age) >= 18 else "未成年人")
# 条件表达式的使用场景：简单的二选一场景
rain = True
print("下雨了" if rain else "天晴了")
is_vip = True
discount = "打八折" if is_vip else "不打折"
print(discount)
