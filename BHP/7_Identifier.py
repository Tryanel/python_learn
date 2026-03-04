# 1.只能使用中文、英文、数字、下划线，且不能以数字开头
name_ = "张三1"
_name = "张三2"
name_1 = "张三3"
名字 = "张三4"
print(name_, _name, name_1, 名字)

# 2.大小写敏感
Name_ = "李四"
print(name_, Name_)

# 3.不可以使用关键字
'''
class = 1
def = 2
'''
# （可以看出关键字也是大小写敏感的）
Class = 1
print(Class)