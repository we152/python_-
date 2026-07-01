# def reg_stu(name,age,gender,city="北京"):
#     print(f"注册成功,姓名:{name},年龄:{age},性别:{gender},城市:{city}")
#     return {"name":name,"age":age,"gender":gender,"city":city}
# stu = reg_stu("张三",18,"男",)
# print(stu)
# st = reg_stu(name="张三",age=18,gender="男",city="南京")
# print(st)

def calc_data(*args,**kwargs):
    min_data = min(*args)
    max_data = max(*args)
    avg_data = sum(args)/len(args)
    if kwargs.get("round")is not None:
        avg_data = round(avg_data,kwargs.get("round"))
    if kwargs.get("print"):
        print(f"计算出的最小值:{min_data},最大值:{max_data},平均值:{avg_data}")
    return min_data,max_data,avg_data
print(calc_data(2,15,24,13,18,26,round=2))
print(calc_data(2,15,24,13,18,26,round=3,print=True))






