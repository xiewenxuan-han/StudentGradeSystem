# ============================================================
# 学生成绩管理系统 - 主程序
# 版本: 1.0
# 功能: 菜单交互、学生管理、成绩统计、数据持久化
# ============================================================

import data_manager as dm
import statistics as stats
import auth
import sys


# ========== 辅助函数 ==========

def input_score(prompt: str) -> float:
    """安全地输入成绩，确保在 0-100 之间"""
    while True:
        try:
            score = float(input(prompt))
            if 0 <= score <= 100:
                return score
            else:
                print("  ⚠ 成绩应在 0-100 之间，请重新输入")
        except ValueError:
            print("  ⚠ 请输入有效的数字")


def confirm_action(prompt: str) -> bool:
    """确认操作，Y/N"""
    while True:
        choice = input(prompt).strip().upper()
        if choice in ("Y", "N"):
            return choice == "Y"
        print("  请输入 Y 或 N")


def display_student(student: dict):
    """格式化显示单个学生信息"""
    sc = student["scores"]
    total = dm.get_total_score(student)
    avg = dm.get_average_score(student)
    print(f"  学号: {student['id']}")
    print(f"  姓名: {student['name']}")
    print(f"  语文: {sc['语文']}  数学: {sc['数学']}  英语: {sc['英语']}")
    print(f"  总分: {total}  平均分: {avg:.2f}")


def display_student_list(students: list):
    """格式化显示学生列表"""
    if not students:
        print("  (无匹配记录)")
        return
    print(f"\n  {'学号':<12} {'姓名':<8} {'语文':>5} {'数学':>5} {'英语':>5} {'总分':>6} {'平均分':>6}")
    print("  " + "-" * 52)
    for stu in students:
        sc = stu["scores"]
        total = dm.get_total_score(stu)
        avg = dm.get_average_score(stu)
        print(f"  {stu['id']:<12} {stu['name']:<8} {sc['语文']:>5} {sc['数学']:>5} {sc['英语']:>5} {total:>6} {avg:>6.2f}")


# ========== 核心功能函数 ==========

def add_student(students: list):
    """功能1: 录入学生信息"""
    print("\n--- 录入学生信息 ---")
    student_id = input("请输入学号: ").strip()
    if not student_id:
        print("  ⚠ 学号不能为空")
        return

    # 检查学号唯一性
    if dm.find_by_id(students, student_id):
        print(f"  ❌ 学号 {student_id} 已存在，无法录入")
        return

    name = input("请输入姓名: ").strip()
    if not name:
        print("  ⚠ 姓名不能为空")
        return

    print("请输入各科成绩（0-100）:")
    chinese = input_score("  语文: ")
    math = input_score("  数学: ")
    english = input_score("  英语: ")

    dm.add_student(students, student_id, name, chinese, math, english)
    dm.save_data(students)
    print(f"  ✅ 学生 {name}({student_id}) 添加成功")


def query_student(students: list):
    """功能2: 查询学生信息"""
    print("\n--- 查询学生信息 ---")
    print("  1. 按学号查询")
    print("  2. 按姓名查询")
    choice = input("请选择查询方式 (1-2): ").strip()

    if choice == "1":
        student_id = input("请输入学号: ").strip()
        stu = dm.find_by_id(students, student_id)
        if stu:
            print("\n  ✅ 查询成功，结果如下:")
            display_student(stu)
        else:
            print(f"  ❌ 未找到学号为 {student_id} 的学生")
    elif choice == "2":
        name = input("请输入姓名: ").strip()
        results = dm.find_by_name(students, name)
        if results:
            print(f"\n  ✅ 查询成功，找到 {len(results)} 条记录:")
            display_student_list(results)
        else:
            print(f"  ❌ 未找到姓名为 '{name}' 的学生")
    else:
        print("  ⚠ 无效选择")


def modify_student(students: list):
    """功能3: 修改学生信息"""
    print("\n--- 修改学生信息 ---")
    student_id = input("请输入要修改的学生学号: ").strip()

    stu = dm.find_by_id(students, student_id)
    if not stu:
        print(f"  ❌ 未找到学号为 {student_id} 的学生")
        return

    print(f"\n当前信息:")
    display_student(stu)
    print("\n请输入新的信息（直接回车表示不修改该项）:")

    new_name = input(f"  姓名 [{stu['name']}]: ").strip()
    new_chinese = input(f"  语文 [{stu['scores']['语文']}]: ").strip()
    new_math = input(f"  数学 [{stu['scores']['数学']}]: ").strip()
    new_english = input(f"  英语 [{stu['scores']['英语']}]: ").strip()

    # 只有输入了内容才更新
    name = new_name if new_name else None
    chinese = float(new_chinese) if new_chinese else None
    math = float(new_math) if new_math else None
    english = float(new_english) if new_english else None

    dm.modify_student(students, student_id, name, chinese, math, english)
    dm.save_data(students)
    print("\n  ✅ 修改成功，修改后信息如下:")
    display_student(dm.find_by_id(students, student_id))


def delete_student(students: list):
    """功能4: 删除学生信息"""
    print("\n--- 删除学生信息 ---")
    student_id = input("请输入要删除的学生学号: ").strip()

    stu = dm.find_by_id(students, student_id)
    if not stu:
        print(f"  ❌ 删除失败，未找到学号为 {student_id} 的学生")
        return

    print(f"\n即将删除以下学生:")
    display_student(stu)

    if confirm_action(f"\n确定要删除学号 {student_id} 的学生吗？(Y/N): "):
        dm.delete_student(students, student_id)
        dm.save_data(students)
        print(f"  ✅ 学号 {student_id} 的学生已删除")
    else:
        print("  ⚠ 已取消删除操作")


def show_statistics(students: list):
    """功能5: 成绩统计"""
    print("\n--- 成绩统计 ---")
    print("  1. 各科平均分、最高分、最低分")
    print("  2. 按总分排序显示")
    print("  3. 成绩筛选（拓展功能）")
    print("  4. 班级排名（拓展功能）")
    choice = input("请选择 (1-4): ").strip()

    if choice == "1":
        if not students:
            print("  暂无学生数据")
            return
        sub_avg = stats.subject_average(students)
        sub_max = stats.subject_max(students)
        sub_min = stats.subject_min(students)
        total_avg = stats.total_average(students)

        print(f"\n  {'':>8} {'语文':>6} {'数学':>6} {'英语':>6}")
        print("  " + "-" * 34)
        print(f"  {'平均分':>6}: {sub_avg['语文']:>6} {sub_avg['数学']:>6} {sub_avg['英语']:>6}")
        print(f"  {'最高分':>6}: {sub_max['语文']:>6} {sub_max['数学']:>6} {sub_max['英语']:>6}")
        print(f"  {'最低分':>6}: {sub_min['语文']:>6} {sub_min['数学']:>6} {sub_min['英语']:>6}")
        print(f"\n  全班总分平均分: {total_avg}")

    elif choice == "2":
        if not students:
            print("  暂无学生数据")
            return
        print("  排序方式: 1. 降序(高→低)  2. 升序(低→高)")
        order = input("请选择: ").strip()
        reverse = order != "2"
        sorted_list = stats.sort_by_total(students, reverse=reverse)
        print(f"\n  {'排序结果 (' + ('降序' if reverse else '升序') + '):'}")
        display_student_list(sorted_list)

    elif choice == "3":
        # 拓展功能: 成绩筛选
        if not students:
            print("  暂无学生数据")
            return
        print("  科目: 1.语文  2.数学  3.英语")
        sub_choice = input("请选择科目: ").strip()
        subject_map = {"1": "语文", "2": "数学", "3": "英语"}
        subject = subject_map.get(sub_choice)
        if not subject:
            print("  ⚠ 无效选择")
            return

        print("  筛选类型: 1.大于等于某分  2.小于等于某分  3.区间")
        filter_type = input("请选择: ").strip()

        if filter_type == "1":
            min_s = float(input(f"请输入最低分: "))
            results = stats.filter_by_subject(students, subject, min_score=min_s)
        elif filter_type == "2":
            max_s = float(input(f"请输入最高分: "))
            results = stats.filter_by_subject(students, subject, max_score=max_s)
        elif filter_type == "3":
            min_s = float(input(f"请输入最低分: "))
            max_s = float(input(f"请输入最高分: "))
            results = stats.filter_by_subject(students, subject, min_s, max_s)
        else:
            print("  ⚠ 无效选择")
            return
        print(f"\n  筛选结果 ({subject}):")
        display_student_list(results)

    elif choice == "4":
        # 拓展功能: 名次排名
        if not students:
            print("  暂无学生数据")
            return
        ranked = stats.calculate_ranking(students)
        print(f"\n  {'名次':<5} {'学号':<12} {'姓名':<8} {'总分':>6} {'平均分':>6}")
        print("  " + "-" * 42)
        for stu in ranked:
            print(f"  第{stu['rank']:<3}名 {stu['id']:<12} {stu['name']:<8} {stu['total']:>6} {stu['average']:>6.2f}")

    else:
        print("  ⚠ 无效选择")


def show_all_students(students: list):
    """显示所有学生信息"""
    print(f"\n--- 所有学生信息 (共{len(students)}人) ---")
    display_student_list(students)


# ========== 主菜单 ==========

def show_menu():
    """显示主菜单"""
    print("\n" + "=" * 48)
    print("  学生成绩管理系统")
    print("=" * 48)
    print("  1. 录入学生信息")
    print("  2. 查询学生信息")
    print("  3. 修改学生信息")
    print("  4. 删除学生信息")
    print("  5. 成绩统计")
    print("  6. 显示所有学生")
    print("  7. 退出系统")
    print("-" * 48)


def get_menu_choice() -> str:
    """获取用户菜单选择，带输入校验"""
    while True:
        choice = input("请输入操作编号 (1-7): ").strip()
        if choice in ("1", "2", "3", "4", "5", "6", "7"):
            return choice
        print("  ⚠ 输入错误，请输入 1-7 之间的数字")


def main():
    """程序入口"""
    # 登录验证（拓展功能）
    if not auth.login():
        sys.exit(0)

    # 加载已有数据
    students = dm.load_data()
    if students:
        print(f"已加载 {len(students)} 条学生记录")

    # 功能调度字典
    actions = {
        "1": lambda: add_student(students),
        "2": lambda: query_student(students),
        "3": lambda: modify_student(students),
        "4": lambda: delete_student(students),
        "5": lambda: show_statistics(students),
        "6": lambda: show_all_students(students),
    }

    # 主循环
    while True:
        show_menu()
        choice = get_menu_choice()

        if choice == "7":
            dm.save_data(students)
            print(f"\n  📁 数据已保存 (共{len(students)}条记录)")
            print("  感谢使用，系统已退出 👋")
            break

        try:
            actions[choice]()
        except KeyboardInterrupt:
            print("\n  返回主菜单")
        except Exception as e:
            print(f"  ❌ 程序异常: {e}")
            print("  请检查输入是否正确")

    sys.exit(0)


if __name__ == "__main__":
    main()
