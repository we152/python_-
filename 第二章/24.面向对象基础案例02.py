# 采用面向对象的编程思想，开发一个购物车管理系统，实现商品信息的添加、修改、删除、查询功能。系统使用自定义对象存储商品数据，通过控制台菜单与用户交互。具体功能如下：
# 1.添加购物车：用户根据提示录入商品名称、以及该商品的价格、数量，保存该商品信息到购物车。
# 2.修改购物车：要求用户输入要修改的购物车商品名称，然后再提示输入该商品的价格、数量，输入完成后修改该商品信息。
# 3.删除购物车：要求用户输入要删除的购物车名称，根据名称删除购物车中的商品。
# 4.查询购物车：将购物车中的商品信息展示出来，格式为：商品名称：xxx，商品价格：xxx，商品数量：xxx。
# 5.退出购物车
class Goods:
    def __init__(self,name,price,num):
        self.name = name
        self.price = price
        self.num = num

    def __str__(self):
        return (f"商品名称:{self.name} | 价格:{self.price} | 数量:{self.num}")

    def update_goods(self, price=None, num=None):
        if price is not None:
            self.price = price
        if num is not None:
            self.num = num

class ShoppingCart:
    def __init__(self):
        self.goods_list = []
    def add_goods(self):#添加
        name = input("请输入商品名称:")
        for goods in self.goods_list:
            if goods.name == name:
                print("该商品已存在")
                return
        price = int(input("请输入商品价格:"))
        num = int(input("请输入商品数量:"))
        goods = Goods(name,price,num)
        self.goods_list.append(goods)
        print('商品添加成功')
    def update(self):
        name = input("请输入要修改的商品名称:")
        target = None
        for goods in self.goods_list:
            if goods.name == name:
                target = goods
                break
        if not target:
            print("未找到该商品！")
            return

        try:
            price = int(input("请输入修改后的商品价格:"))
            num = int(input("请输入修改后的商品数量:"))
        except ValueError:
            print("输入错误！价格和数量必须为数字")
            return
        if price < 0 or num < 0:
            print("价格和数量不能为负数")
            return

        # 调用原有对象的方法修改数据
        target.update_goods(price, num)
        print("商品信息修改成功")
    def del_goods(self):#删除
        name = input("请输入要删除的商品名称:")
        for goods in self.goods_list:
            if goods.name == name:
                self.goods_list.remove(goods)
    def list_goods(self):
        for goods in self.goods_list:
            print(goods)
    def run(self):
        print(f"欢迎使用购物车管理系统")
        while True:
            print()
            print("# # # # # # # # # # # # # # # # # # # # # # # # # ")
            print("# 1.添加商品 2.修改商品 3.删除商品 4.查询商品 5.退出系统 #")
            print("# # # # # # # # # # # # # # # # # # # # # # # # # ")
            print()
            choice = input("请输入要执行的操作,输入1-5:")
            match choice:
                case "1":
                    self.add_goods()
                case "2":
                    self.update()
                case "3":
                    self.del_goods()
                case "4":
                    self.list_goods()
                case "5":
                   print("Bye~")
                   break
                case _:
                   print("请输入1-5的操作")

if __name__ == "__main__":
    shopping_cart = ShoppingCart()
    shopping_cart.run()






















