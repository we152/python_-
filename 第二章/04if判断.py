# OK_account = "123456"
# OK_password = "654321"
# account = input("请输入账号:")
# password = input("请输入密码:")
# if account == OK_account and password == OK_password:
#     print("登录成功")
# else:
#     print("登录失败")
# year = int(input("请输入年份:"))
# if year % 4 == 0 and year % 100 != 0 or year % 400 == 0:
#     print(f"{year}是闰年")
# else:
#     print(f"{year}是平年")
# a = int(input("请输入数字:"))
# if a %2 == 0:
#     print(f"{a}是偶数")
# else:
#     print(f"{a}是奇数")
# age = int(input("请输入年龄:"))
# # if age >= 18:
# #     print("成年")
# # else:
# #     print("未成年")
# a = int(input("请输入数字:"))
# if a > 0:
#     print("正数")
# else:
#     print("负数")
# a = int(input("请输入成绩:"))
# if a >=85:
#     print("优秀")
# elif 60<=a<=85:
#     print("及格")
# else:
#     print("不及格")
#
# a = int(input("请输入金额:"))
# if a >=500:
#
#     print("8折")
# elif 300 <= a< 500:
#     print("9折")
# elif 100 <= a < 300:
#     print("95折")
# elif a < 100:
#     print("无折扣")
# a = int(input("请输入第一条边:"))
# b = int(input("请输入第二条边:"))
# c = int(input("请输入第三条边:"))
# if a + b > c and a + c > b and b + c > a:
#     if a == b == c:
#         print(f"{a},{b},{c}能构成等边三角形")
#     elif a == b or b == c or a == c:
#         print(f"{a},{b},{c}能构成等腰三角形!!!")
#     else:
#         print(f"{a},{b},{c}能构成普通三角形!!!")
# else:
#     print(f"{a},{b},{c}不能构成三角形!!!")

a = int(input("请输入用电度数:"))
if a <= 2880:
    print(f"电费:{a*0.4883}")
elif 2880 <= a <= 4800:
    print(f"电费:{a * 0.5383}")
elif a > 4800:
    print(f"电费{a * 0.7883}")















