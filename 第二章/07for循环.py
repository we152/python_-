# 计算1-100之间的奇数之和
# a = 0
# for i in range(1,101,2):
#     a += i
# print(f"1-100之间的奇数之和:{a}")

# 计算100-500之间3的倍数之和
# a = 0
# for i in range(102,501,3):
#     a += i
# print(f"100-500之间3的倍数之和:{a}")
# a = int(input("请输入长度:"))
# b = int(input("请输入宽度:"))
# for i in range(b):
#     for j in range(a):
#         print("*",end="喵")
#     print()

# for i in range(1,10):
#     for j in range(1,i+1):
#         print(f"{j}x{i}={i*j}", end="\t")
#     print()
# a = int(input("请输入数字:"))
# for i in range(1,a+1):
#     for j in range(1,i+1):
#         print(j,end=" ")
#     print()
a = int(input("请输入棋盘大小:"))
for i in range(a):
    for j in range(a):
        if (i+j)%2==0:
            print("■",end=" ")
        else:
            print("◻",end=" ")
    print()





