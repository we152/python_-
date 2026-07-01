# 1.导入模块
# import utils.my_fun
# utils.my_fun.log_sep4()

#2.导入模块中的功能
from utils import my_fun
my_fun.log_sep1()
#注意:通过 from utils import * 导入包下的所有模块,需要__init__.py文件中添加__all__=[]
from utils import *


