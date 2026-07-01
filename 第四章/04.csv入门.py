#csv 操作-方式一:文件操作原始操作
#写入
# with open('csv_data/01.csv', 'w', encoding='utf-8') as f:
#     f.write("姓名,年龄,性别,爱好\n")
#     f.write("小王,18,男,football\n")
#     f.write("小张,19,女,python\n")
#     f.write("小李,20,男,basketball\n")
#     f.write("小王,21,女,go\n")

#读取
# with open('csv_data/01.csv', 'r', encoding='utf-8') as f:
#     for line in f:
#         print(line.strip())

#csv 操作-方式二:csv模块
import csv
#写入
with open('csv_data/02.csv', 'w', encoding='utf-8', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=["姓名", "年龄", "性别", "爱好"])
    writer.writeheader()#写入表头
    writer.writerow({"姓名": "小王", "年龄": 18, "性别": "男", "爱好": "football"})
    writer.writerow({"姓名": "小张", "年龄": 19, "性别": "女", "爱好": "python"})
    writer.writerow({"姓名": "小李", "年龄": 20, "性别": "男", "爱好": "basketball"})
    writer.writerow({"姓名": "小王", "年龄": 21, "性别": "女", "爱好": "go"})


#读取
with open('csv_data/02.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(row)