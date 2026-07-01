#函数的参数类型
# def add (x,y):
#     return x+y
# def sub (x,y):
#     return x-y
# def mul (x,y):
#     return x*y
# def div (x,y):
#     return x/y
# def calc(x,y,oper):
#     return oper(x,y)
# print(calc(2,3,add))
#匿名函数,简单的一行函数
# lambda x, y : x + y
# a = lambda x, y : x + y
# print(a(1, 2))

#案列1:计算n的递归
#递归调用是函数自己调用自己的情况,递归要有终结点
# def jc(n):
#     if n == 1:
#         return 1
#     else:
#         return n * jc(n-1)
#     return jc(n)
# print(jc(5))


# 定义一个函数，用于根据传入的一批商品信息（商品名、价格、数量）、优惠（优惠券、积分抵扣）、运费信息计算订单的总金额。
# 具体规则如下：
# 优惠券需要商品金额满 5000 才可以使用，且优惠券金额不能超过商品总价。
# 积分抵扣需要商品总金额满 5000 才可以使用，100 积分抵扣 1 元（且抵扣金额不能超过商品总价，积分只能整百抵扣）。

def calc_order_cost(*args, coupon=0, score=0, express=0.0):
    """
    根据传入的一批商品信息（商品名、价格、数量）、优惠（优惠券、积分抵扣）、运费信息计算订单的总金额。
    :param args: 商品信息(商品名称,价格,数量)----->如:("鼠标",188,2)
    :param coupon: 优惠劵
    :param score: 积分
    :param express: 运费
    :return: 订单总金额
    """
    #订单总金额 = 商品总金额 - 要回去 - 积分抵扣 + 运费
    #1.计算商品总金额
    total_price = [goods[1] * goods[2] for goods in args]
    total_cost = sum(total_price)

    #2.扣减优惠券
    if total_cost >=5000 and coupon <= total_cost:
        total_cost -= coupon

    #3.扣减积分抵扣
    if total_cost >=5000 and score//100 <= total_cost:
        total_cost -= score//100

    #4.添加运费
    total_cost += express
    return total_cost
print(calc_order_cost(("鼠标",188,2),("键盘",388,1),coupon=100,score=4000,express=9.9))

