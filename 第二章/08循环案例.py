while True:
    username  = input("请输入正确的用户名:")
    password  = input("请输入正确的密码:")
    if username == "" or password == "":
        print("用户名或密码不能为空!")
        continue
    if username == "admin" and password == "123456":
        print("登录成功")
        break
    elif username == "yang" and password == "654321":
        print("登录成功")
        break
    else:
        print("用户名或密码错误请重新登录!")






