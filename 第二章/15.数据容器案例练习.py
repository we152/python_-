# #开发一个教务管理系统，在该系统中可以维护和管理学员的成绩信息，具体需求如下：
#
# 1.  添加学生信息：根据提示录入学生姓名、语文、数学、英语成绩，录入完成保存到系统中。
# 2.  修改学生信息：要求输入要修改的学生姓名，然后再提示输入语文、数学、英语成绩，输入完成后修改学员信息。
# 3.  删除学生信息：要求输入要删除的学生姓名，根据姓名删除学生信息。
# 4.  查询学生信息：要求输入要查询的学生姓名，根据姓名查询学生信息并输出。
# 5.  列出所有学生：遍历所有学生信息并输出。
# 6.  统计班级成绩：统计班级语文、数学、英语成绩的最高分、最低分、平均分，以及语文、数学、英语最高分和最低分的学员姓名。
# 7.  退出系统。
#
# ---
# 需要我帮你直接写出这个教务管理系统的完整Python代码吗？

a = {}
cd = """
###################################################【菜单】###################################################
# 1. 添加学生信息   2. 修改学生信息   3. 删除学生信息   4. 查询学生信息   5. 列出所有学生   6. 统计班级成绩   7. 退出系统   #
############################################################################################################
"""
while True:
    print(cd)
    sz = input("请选择要执行的操作(1-7):")
    match sz:
        case "1":  # 1.  添加学生信息：根据提示录入学生姓名、语文、数学、英语成绩，录入完成保存到系统中。
            name = input("请输入学生姓名:")
            yw = int(input("请输入学生语文成绩:"))
            sx = int(input("请输入学生数学成绩:"))
            yy = int(input("请输入学生英语成绩:"))
            if name in a:
                print("数据已存在!")
            else:
                a[name] = {"语文成绩":yw,"数学成绩":sx,"英语成绩":yy}
            print(f"添加{name}成功~")
        case "2":  # 2.  修改学生信息：要求输入要修改的学生姓名，然后再提示输入语文、数学、英语成绩，输入完成后修改学员信息。
            name = input("请输入要修改的学生姓名:")
            if name not in a:
                print("数据不存在!")
            else:
                yw = int(input("请输入要修改的语文成绩:"))
                sx = int(input("请输入要修改的数学成绩:"))
                yy = int(input("请输入要修改的英语成绩:"))
                a[name] = {"语文成绩": yw, "数学成绩": sx, "英语成绩": yy}
                print("数据修改成功~")
        case "3":  # 3.  删除学生信息：要求输入要删除的学生姓名，根据姓名删除学生信息。
            name = input("请输入要删除的学生姓名:")
            if name not in a:
                print("数据不存在!")
            else:
                del a[name]
                print("数据已删除~")
        case "4":  # 4.  查询学生信息：要求输入要查询的学生姓名，根据姓名查询学生信息并输出。
            name = input("请输入学生姓名:")
            if name not in a:
                print("数据不存在!")
            else:
                 z = a[name]
                 print(f"姓名:{name},语文成绩:{z['语文成绩']},数学成绩:{z['数学成绩']},英语成绩:{z['英语成绩']}")
        case "5":  # 5.  列出所有学生：遍历所有学生信息并输出。
            for name in a.keys():
                z = a[name]
                print(f"姓名:{name},语文成绩:{z['语文成绩']},数学成绩:{z['数学成绩']},英语成绩:{z['英语成绩']}")
        case "6":  # 6.  统计班级成绩：统计班级语文、数学、英语成绩的最高分、最低分、平均分，以及语文、数学、英语最高分和最低分的学员姓名。
            if not a:
                print("暂无学生数据，无法统计！")
            else:
                yw_scores = []
                sx_scores = []
                yy_scores = []
                stu_names = list(a.keys())

                for name in stu_names:
                    info = a[name]
                    yw_scores.append(info["语文成绩"])
                    sx_scores.append(info["数学成绩"])
                    yy_scores.append(info["英语成绩"])

                # 语文统计
                yw_max = max(yw_scores)
                yw_min = min(yw_scores)
                yw_avg = sum(yw_scores) / len(yw_scores)
                yw_max_name = [n for n in stu_names if a[n]["语文成绩"] == yw_max]
                yw_min_name = [n for n in stu_names if a[n]["语文成绩"] == yw_min]

                # 数学统计
                sx_max = max(sx_scores)
                sx_min = min(sx_scores)
                sx_avg = sum(sx_scores) / len(sx_scores)
                sx_max_name = [n for n in stu_names if a[n]["数学成绩"] == sx_max]
                sx_min_name = [n for n in stu_names if a[n]["数学成绩"] == sx_min]

                # 英语统计
                yy_max = max(yy_scores)
                yy_min = min(yy_scores)
                yy_avg = sum(yy_scores) / len(yy_scores)
                yy_max_name = [n for n in stu_names if a[n]["英语成绩"] == yy_max]
                yy_min_name = [n for n in stu_names if a[n]["英语成绩"] == yy_min]

                print("===== 班级成绩统计 =====")
                print(
                    f"【语文】最高分：{yw_max} 分(学生：{'、'.join(yw_max_name)})，最低分：{yw_min} 分(学生：{'、'.join(yw_min_name)})，平均分：{yw_avg:.2f}")
                print(
                    f"【数学】最高分：{sx_max} 分(学生：{'、'.join(sx_max_name)})，最低分：{sx_min} 分(学生：{'、'.join(sx_min_name)})，平均分：{sx_avg:.2f}")
                print(
                    f"【英语】最高分：{yy_max} 分(学生：{'、'.join(yy_max_name)})，最低分：{yy_min} 分(学生：{'、'.join(yy_min_name)})，平均分：{yy_avg:.2f}")
        case "7":  # 7.  退出系统。
            print("Bye")
            break
        case _:
            print("非法操作!")
