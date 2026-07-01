#__all__是一个模块级别的特殊变量,用于指定 from 模块名 import * 时会导入哪些功能(*通配了哪些功能)
# __all__ = ["PI", "log_sep1", "log_sep3"]

PI = 3.14159
NAME = "yc"

def log_sep1():
    print("- " * 30)
def log_sep2():
    print("# " * 30)
def log_sep3():
    print("+ " * 30)
def log_sep4():
    print("* " * 30)
#__name__:Python中的内置变量,表示当前模块的名字
#执行当前文件,则会执行如下代码;如果被当作模块导入,如下代码不执行;
if __name__ == "__main__":
   log_sep1()







