import json
#写入json数据文件
user = {
    "name": "晨哥",
    "age": 20,
    "city": "北京"
}
with open("resources/user.json", "w", encoding="utf-8") as f:
    # ensure_ascii=False 保存中文默认为乱码，设置成False可以保存中文Ture
    # indent=4 缩进
    json.dump(user, f, ensure_ascii=False, indent=4)

#读取json数据文件
with open("resources/user.json", "r", encoding="utf-8") as f:
    user = json.load(f)
    print(user)