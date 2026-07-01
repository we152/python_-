#函数要先定义再调用,汉书通过缩进来展示归属关系
# def ont_line():
#     print("--------------------------------")
#     print("--------------------------------")
# ont_line()

#定义函数的参数是形参,调用函数的参数是实参,函数可以有多个返回值
def yuan_area_len(r):
    """
    :param r: 半径
    :return: 圆的面积,圆的周长
    """
    return round(3.14*r*r,1),round(3.14*2*r,1)#封装到元组

area,len = yuan_area_len(10)#元组解包
print(area)
print(len)





