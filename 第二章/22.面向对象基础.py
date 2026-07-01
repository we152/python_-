# class Car:
#     #__init__方法是初始化的方法,会在对象创建时自动调用,可以在该方法中为对象设置对应的属性
#     #self:是第一个参数,表示当前所创建出来的实例对象
#     def __init__(self, c_brand, c_name, c_price):
#         self.brand = c_brand
#         self.name = c_name
#         self.price = c_price
#         print("Car类对象创建完毕")
# c1 = Car("BWM", "X5", "500000")
# print(c1.__dict__)#会将对象中的所有属性以字典的形式输出出来

class Car:
    #类属性,全部共享
    a = 10

    #实例属性
    def __init__(self, c_brand, c_name, c_price):
        self.brand = c_brand
        self.name = c_name
        self.price = c_price
        print("Car类对象创建完毕")

    #定义实例方法
    def running(self):
        print(f"{self.brand} {self.name}正在高速行驶中")

    def total_cost(self, discount, rate):
        """
        计算车的总费用包含车的价格和税费
        :param discount: 折扣
        :param rate: 税费
        :return: 提车总费用
        """
        total_cost = self.price * discount + self.price * rate
        return total_cost

# 魔法方法
    def __str__(self):
        return f"{self.brand} {self.name} {self.price}"

    def __eq__(self, other):
        return self.brand == other.brand and self.name == other.name and self.price == other.price

    def __lt__(self, other):
        return self.price < other.price


c1 = Car("BWM", "X5", 800000)
print(c1)
# c1.running()
# total = c1.total_cost(0.9, 0.1)
# print(total)
c2 = Car("BYD", "X5", 800000)
print(c2)
print(c1 == c2)
print(c1 > c2)
print(Car.a)




