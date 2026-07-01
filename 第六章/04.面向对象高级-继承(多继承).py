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


class HuaweiAiDriving():
    def __init__(self, version = "V1.0"):
        self.version = version

    def run(self):
        print(f'使用华为AI智能驾驶系统{self.version}正在行驶 ...')


class WenjieCar(Car, HuaweiAiDriving):
    def __init__(self, brand, model, color, owner, version="V1.0"):
        super().__init__(brand, model, color, owner)
        HuaweiAiDriving.__init__(self, version)

    def run(self):
        super().run()
        self.ai.run()


if __name__ == '__main__':
    c = WenjieCar("华为", "X5", "深空灰", "张三")
    print(c.__dict__)

print(WenjieCar.mro())#获取类的继承顺序



