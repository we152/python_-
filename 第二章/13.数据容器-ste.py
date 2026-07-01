#定义空集合
a = set()

#adda():添加元素到集合
# s1 = {1,2,3,4,5}
# print(s1)
# s1.add(6)
# print(s1)
# #remove():移除集合中的指定元素
# s1.remove(6)
# print(s1)
# #pop():随机删除集合中的元素并返回
# e = s1.pop()
# print(e)
# print(s1)
# #clear():清空集合
# s1.clear()
# print(s1)
# #difference():求两个集合的差集
# s2 = {12,13,14,15}
# s3 = {12,19,45,15,10}
# print(s2.difference(s3))
# print(s3.difference(s2))
#
# #union():求两个集合的并集
# print(s2.union(s3))
# #intersection():求两个集合的交集
# print(s2.intersection(s3))


# 选修足球学生名单
football_set = {"王林", "曾牛", "徐立国", "遁天", "天运子", "韩立", "厉飞雨", "乌丑", "紫灵"}
# 选修篮球学生名单
basketball_set = {"张铁", "墨居仁","王林", "姜老道", "曾牛", "王蝉", "韩立", "天运子", "李化元", "厉飞雨", "云露"}
# 选修法语学生名单
french_set = {"许木", "王卓", "十三", "虎咆", "姜老道", "天运子",  "红蝶", "厉飞雨", "韩立", "曾牛"}
# 选修艺术学生名单
art_set = { "遁天", "天运子", "韩立", "虎咆", "姜老道", "紫灵"}

fa_set = french_set & art_set
print(f"同时选修法语和艺术的学生:{fa_set}")

all_set = football_set & basketball_set & french_set & art_set
print(f"同时选修所有课程的学生:{all_set}")

fb_set = football_set - basketball_set
print(f"选修了足球但没有选篮球的学生:{fb_set}")

all_list = [*football_set, *basketball_set, *french_set,*art_set]
for item in all_list:
    print(f"{item}选修课程数量:{all_list.count(item)}")






