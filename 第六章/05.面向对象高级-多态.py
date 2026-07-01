"""
封装：将数据(属性)和操作数据的方法绑定在一起，形成一个独立的单元(类)，保护数据不被外部访问，通过访问修饰符实现封装。
1. 私有属性：在属性名前加双下划线__
2. 私有方法：在方法名前加双下划线__
"""


class Car:  # 1个用法
    def __init__(self, brand, model, color, owner):
        self.brand = brand  # 品牌(公有属性)
        self.model = model  # 型号(公有属性)
        self.color = color  # 颜色
        self.__owner = owner  # 拥有者(私有属性)

    def start(self):  # 启动 1个用法
        print(f'{self.brand} {self.model} 正在启动...')

    def run(self):  # 行驶
        print(f'{self.brand} {self.model} 正在行驶...')

    def stop(self):  # 停止
        print(f'{self.brand} {self.model} 停止行驶...')

    def __get_omner(self):  # 私有方法
        return self.__owner[0:1] + "**"

    def charge(self):
        print(f'{self.brand} {self.model} 开始补充燃料...')


#燃油车
class FuelCar(Car):
    def charge(self):
        # 调用父类的方法super(), 父类名.方法名(self)
        super().charge()
        print(f'{self.brand} {self.model} 开始加油...')

#电车
class ElectricCar(Car):
    def charge(self):
        print(f'{self.brand} {self.model} 开始充电...')


def handle_charge(car: Car): # 多态
    car.charge()


if __name__ == '__main__':
    handle_charge(FuelCar(' Audi', 'A6', 'white', '张三'))
    handle_charge(ElectricCar(' Audi', 'A6', 'white', '张三'))





