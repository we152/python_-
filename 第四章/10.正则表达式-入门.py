import re

s1 = "16620054333是手机号,QQ号15584903755"
s2 = "13720063888是手机号,QQ号13275821933"

#match - 从字符串的开头开始匹配---->Match对象
# result = re.match(r"1[3-9]\d{9}", s1)
# print( result.group())#获取到匹配的结果
# print( result.span())#获取匹配的索引
# print( result.start())#获取匹配项的开始索引
# print( result.end())#获取匹配项的结束索引

#search - 从字符串的任意位置开始匹配---->Match对象
# result = re.search(r"1[3-9]\d{9}", s1)
# print( result.group())#获取到匹配的结果
# print( result.span())#获取匹配的索引
# print( result.start())#获取匹配项的开始索引
# print( result.end())#获取匹配项的结束索引

#findall - 获取所有匹配的字符串---->List
result = re.findall(r"1[3-9]\d{9}", s2)
print(result)
