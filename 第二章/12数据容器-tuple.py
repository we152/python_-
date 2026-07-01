# t1 = (12,15,25,36,42,38,71)
# print(t1.count(12))
#
# print(t1.index(15))
# #组包:将多个值合并到一个容器内
# #解包:将容器内的元素分别赋值给多个变量
# #元组解包时*表示收集剩余的所有元素
# s = (21,15,45,76,35,61,82)
# a, b, *c = s
# print(a, b)
# print(c)

students = (
("s001", "王林", 85, 92, 78),
("s002", "李慕婉", 92, 88, 95),
("s003", "十三", 78, 85, 82),
("s004", "曾牛", 88, 79, 91),
("s005", "周轶", 95, 96, 89),
("s006", "王卓", 76, 82, 77),
("s007", "红蝶", 89, 91, 94),
("s008", "徐立国", 75, 69, 82),
("s009", "许木" , 86, 89, 98),
("s010", "遁天", 66, 59, 72),
)
#1.计算每个学生的总分,平均成绩
print("学号\t\t姓名\t\t语文\t\t数学\t\t英语\t\t平均分")
for s in students:
    total = s[2]+s[3]+s[4]
    avg = total/3
    print(f"{s[0]} \t {s[1]} \t {s[2]} \t {s[3]} \t {s[4]} \t {avg:.1f}")

#2.统计各科成绩的最低分,最高分,平均成绩
chinese_scores = [s[2] for s in students]
math_scores = [s[3] for s in students]
english_scores = [s[4] for s in students]
print(f"语文最低分:{min(chinese_scores)},最高分{max(chinese_scores)},平均分{sum(chinese_scores)/len(chinese_scores)}")
print(f"数学最低分:{min(math_scores)},最高分{max(math_scores)},平均分{sum(math_scores)/len(math_scores)}")
print(f"英语最低分:{min(english_scores)},最高分{max(english_scores)},平均分{sum(english_scores)/len(english_scores)}")

#3.查找成绩优秀平均分大于90的人
print("优秀学生名单:")
for s in students:
    total = s[2]+s[3]+s[4]
    avg = total/3
    if avg > 90:
      print(f"学号:{s[0]} 姓名:{s[1]} 平均分:{avg:.1f}")

