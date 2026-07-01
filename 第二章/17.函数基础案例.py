# # 1. 定义一个函数：根据传入的底和高计算三角形面积的函数（三角形面积 = 底 * 高 / 2）。
# def sj_area(d,h):
#     """
#     传入的底和高计算三角形面积的函数
#     :param d: 底边
#     :param h: 高
#     :return: 三角形面积
#     """
#     return d*h/2
# print("三角形的面积是:",sj_area(10,5))
#
# # 2. 定义一个函数：计算传入的字符串中元音字母的个数（元音字母为 aeiouAEIOU）。
# def count_aeiou(s):
#     """
#     计算传入的字符串中元音字母的个数
#     :param s: 字符串
#     :return: 字符串中元音字母的个数
#     """
#     num = 0
#     for a in s:
#         if a in "aeiouAEIOU":
#             num += 1
#     return num
# print(count_aeiou("Hello World Hello Python"))
#
# # 3. 定义一个函数：计算传入的班级学员高考成绩列表中成绩的最高分、最低分、平均分（保留1位小数），并返回。
# def cj(list):
#     max_s = max(list)
#     min_s = min(list)
#     avg = round(sum(list)/len(list),1)
#     return max_s, min_s, avg
# w = [1,2,3,4,5,6,7,8,9,10]
# max_sc, min_sc, avg_sc = cj(w)
# print("最高分:",max_sc)
# print("最低分:",min_sc)
# print("平均分:",avg_sc)

# 1. 定义一个函数，根据传入的分数，计算对应的分数等级并返回。
# - 分数 >= 90: A
# - 分数 >= 75: B
# - 分数 >= 60: C
# - 分数 < 60: D
def fsh(f):
    """
    根据传入的分数，计算对应的分数等级
    :param f: 分数
    :return: 分数等级
    """
    if f >= 90:
        return "A"
    elif f >= 75:
        return "B"
    elif f >= 60:
        return "C"
    else:
        return "D"
print(fsh(99))

# 2. 定义一个函数，用于判断一个字符串是否是回文串，返回bool值。
# - 把字符串反转，如果和原字符串相同，就是回文串。（如: "level", "radar", "黄山落叶松叶落山黄"）
def hw(str):
    """
    用于判断一个字符串是否是回文串
    :param str: 字符串
    :return: 回文
    """
    if str == str[::-1]:
        return "回文"
    else:
        return "不是回文"
o = "lev"
print(hw(o))

# 3. 定义一个函数：完成时间转换功能，将传入的秒转换为小时、分钟、秒。
def convert_seconds(seconds):
    """
    将传入的秒转换为小时、分钟、秒
    :param seconds: 秒
    :return: 小时、分钟、秒
    """
    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    sec = seconds % 60
    return hours, minutes, sec

h, m, s = convert_seconds(3661)
print(f"{h}小时{m}分钟{s}秒")  # 输出 1小时1分钟1秒

# 4. 定义一个函数：根据传入的三角形三个边的边长，判定三角形的类型（等边、等腰、普通，或者不能构成三角形）。
def sjx(a,b,c):
    if a + b > c and a + c > b and b + c > a:
        return "普通三角形"
    elif a == b == c:
        return "等边三角形"
    elif a == b or b == c or c == a:
        return "等腰三角形"
    else:
        return "不构成三角形"
print(sjx(4,5,6))












