# s = ["A","x","M","O","B","K","C","W"]
# print(s[0:6:2])
# print(type(s[0:6:2]))

# s = [35,89,46,92,48,15,85,64,71,92,123,205]
# #尾部追加元素
# s.append(99)
# print(s)
# #在索引前插入元素
# s.insert(0,12)
# print(s)
# #移除列表中第一个匹配到的值
# s.remove(92)
# print(s)
# #删除指定位置的元素默认删最后一个
# s.pop(1)
# print(s)
# #对同一类型元素进行排序
# s.sort()
# print(s)
# #使列进行前后翻转
# s.reverse()
# print(s)

# a_list = []
# for i in range(10):
#     a = int(input("请输入10个数"))
#     a_list.append(a)
# print(a_list)
# a_list.sort()
# print(a_list)
# print("最小值:",min(a_list),"最大值:",max(a_list))
# print("平均值:",sum(a_list)/len(a_list))

# num_list1 = [13,25,68,45,73,24,81,46]
# num_list2 = [21,45,93,75,65,38,17,25]
# num_list = num_list1+num_list2
# print(num_list)
# new_list = []
# for num in num_list:
#     if num not in new_list:
#       new_list.append(num)
# print(new_list)

a = [15,32,71,24,86,11,26,42]
b = [i**2 for i in a if i%2==0]
b.sort()
print(b)









