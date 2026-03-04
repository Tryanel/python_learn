# 类型转换
# 整数转字符串
num_str = str(11)
print(type(num_str), num_str)

# 浮点数转字符串
float_str = str(11.345)
print(type(float_str), float_str)

# 字符串转整数
num = int("11")
print(type(num), num)

# 字符串转浮点数
float_num = float("11.345")
print(type(float_num), float_num)

'''
想要转换为数字，要求引号内只能有数字
alpha = int('a') ✖错误
print(type(alpha), alpha)
'''