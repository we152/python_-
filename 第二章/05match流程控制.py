# a = float(input("请输入第一个数:"))
# b = float(input("请输入第二个数:"))
# c = input("请输入+ - * /:")
# match c:
#     case "+":
#        print(f"{a} + {b} = {a+b}")
#     case "-":
#         print(f"{a} - {b} = {a-b}")
#     case "*":
#         print(f"{a} * {b} = {a*b}")
#     case "/" if b != 0:
#         print(f"{a} / {b} = {a/b}")
#     case _:
#         print('报错')
from unittest import case
while True:
    a = input("输入动作:")
    match a:
        case "上"|"w"|"W":
            print("角色向上移动")
        case "下"|"s"|"S":
            print("角色向下移动")
        case "左"|"a"|"A":
            print("角色向左移动")
        case "右"|"d"|"D":
            print("角色向右移动")
        case "跳"|" ":
            print("角色跳跃")
        case "攻击"|"j"|"J":
            print("角色发动攻击")
        case "退出"|"esc"|"ESC":
            print("角色退出游戏")
        case _:
            print("无响应")












