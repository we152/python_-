# s = "Hello_world_Hello_Python"
# #find()查找字符串第一次出现的索引位置
# a = s.find("_")
# print(a)
#
# #count()统计字符串在指定字符串中出现的次数
# c = s.count("o")
# print(c)
#
# #upper()转为大写
# su = s.upper()
# print(su)
#
# #lower()转为小写
# sl = s.lower()
# print(sl)
#
# #split()将字符串按指定字符串切割-列表
# slist = s.split("_")
# print(slist)
#
# #strip()去掉字符串两边的空格
# ss = s.strip()
# print(ss)
#
# #replace()将字符串中的指定字串替换为新的字串
# re = s.replace("_","*")
# print(re)
#
# #startswith()/endswith判断字符串是否是以指定的字符串开头/结尾,返回布尔值
# st = s.startswith("Hello")
# ed = s.endswith("Hello")
# print(st)
# print(ed)

# mail = input("请输入一个邮箱:")
# if mail.count("@") == 1 and mail.count(".") >= 1:
#     print(f"{mail}邮箱格式正确")
# else:
#     print(f"{mail}邮箱格式错误")

# a = input("请输入一个字符串:")
# if a == a[::-1]:
#     print(a,"是回文")
# else:
#     print(a, "不是回文")

new_list=[]
for i in range (3):
    s = input(f"请输入{i+1}个字符串:")
    a = s[::-1].upper()
    new_list.append(a)
print(new_list)
for num in new_list:
    print(num)


