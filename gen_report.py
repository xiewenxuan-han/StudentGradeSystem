# -*- coding: utf-8 -*-
"""生成实验报告 Word 文档"""
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document()

style = doc.styles["Normal"]
style.font.name = "宋体"
style.font.size = Pt(12)

# 封面
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("学生成绩管理系统\n综合实验设计报告")
r.font.size = Pt(22)
r.font.bold = True

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(20)
p.add_run("班级：______  姓名：______  学号：________").font.size = Pt(12)

# 一、实验概述
doc.add_heading("一、实验概述", level=1)
doc.add_heading("1.1 实验目的", level=2)
doc.add_paragraph(
    "本实验以学生成绩管理系统为课题，通过实际编程训练达到以下目标："
    "熟练运用 Python 基础语法（变量、数据类型、条件判断、循环结构、函数定义），"
    "掌握列表、字典等常用数据结构在数据处理中的应用；学会使用 JSON 文件实现数据持久化存储，"
    "程序退出后数据不丢失；培养模块化编程思维，将系统功能拆分为独立函数和文件，"
    "提升代码的可读性和可维护性；掌握程序调试方法，能自主识别并解决语法和逻辑错误；"
    "完成实验报告规范撰写，提升技术文档书面表达能力。"
)

doc.add_heading("1.2 实验课题与周期", level=2)
doc.add_paragraph("课题：学生成绩管理系统。实验周期为 3 周，分为基础搭建、功能完善、报告撰写三个阶段。")

doc.add_heading("1.3 开发环境", level=2)
doc.add_paragraph(
    "开发工具：PyCharm 2024；编程语言：Python 3.10；运行平台：Windows 11。"
    "依赖库：json（内置）、sys（内置），核心功能无需第三方库。"
)

# 二、系统设计
doc.add_heading("二、系统设计", level=1)
doc.add_heading("2.1 整体设计思路", level=2)
doc.add_paragraph(
    "系统采用控制台交互模式，通过菜单编号选择功能。整体采用数据层-逻辑层-展示层三层架构："
    "data_manager.py 负责学生增删改查和 JSON 读写；statistics.py 负责成绩统计、排序、筛选和排名；"
    "main.py 负责菜单渲染和用户交互；auth.py 提供登录验证。各模块通过函数调用传递数据，耦合度低。"
)

doc.add_heading("2.2 功能模块划分", level=2)
doc.add_paragraph(
    "（1）main.py：程序入口，主菜单循环与功能调度。\n"
    "（2）data_manager.py：核心数据操作，封装添加、查询、修改、删除及 JSON 持久化。\n"
    "（3）statistics.py：成绩分析，各科统计、排序、筛选、排名。\n"
    "（4）auth.py：登录验证，防止未授权访问。\n\n"
    "程序流程：启动 -> auth.login() 登录 -> load_data() 加载数据 -> 主菜单循环 -> save_data() 保存 -> 退出。"
)

doc.add_heading("2.3 数据结构设计", level=2)
doc.add_paragraph(
    "学生信息采用字典+列表组合存储。每个学生为一个字典：\n"
    '  {"id": "2025010001", "name": "张三",\n'
    '   "scores": {"语文": 85, "数学": 92, "英语": 78}}\n'
    "所有学生组成列表 students = [{...}, {...}]。\n"
    "持久化采用 JSON 格式存储到 data.json，使用 json.dump/load 进行读写。"
    "JSON 可读性好、跨平台兼容、Python 原生支持。"
)

# 三、功能实现
doc.add_heading("三、功能实现", level=1)

doc.add_heading("3.1 学生信息录入", level=2)
doc.add_paragraph(
    "实现思路：输入学号后调用 find_by_id() 检查重复，存在则提示学号已存在并终止；"
    "不存在则输入姓名和三科成绩。成绩输入使用 input_score() 校验 0-100 范围。"
    "构建字典追加到 students 列表并保存。核心代码：\n"
    "  def add_student(students, student_id, name, c, m, e):\n"
    "      if find_by_id(students, student_id): return False\n"
    "      students.append({\"id\":student_id, \"name\":name,\n"
    "          \"scores\":{\"语文\":c,\"数学\":m,\"英语\":e}})\n"
    "      return True"
)

doc.add_heading("3.2 学生信息查询", level=2)
doc.add_paragraph(
    "提供按学号精确查询和按姓名模糊查询两种方式。按学号调用 find_by_id() 直接匹配，"
    "按姓名使用 in 运算符进行不区分大小写的子串匹配，支持返回多条结果。"
    "查询成功后用 display_student() 或 display_student_list() 格式化输出。"
)

doc.add_heading("3.3 学生信息修改", level=2)
doc.add_paragraph(
    "输入学号后先查找学生，不存在则提示未找到。存在则显示当前信息后逐项提示输入新值，"
    "回车跳过不修改的项（空字符串判定为 None，不触发更新），实现灵活字段级更新。"
)

doc.add_heading("3.4 学生信息删除", level=2)
doc.add_paragraph(
    "输入学号后查找学生，不存在则提示原因。存在则显示信息并用 confirm_action() 弹出 Y/N 确认，"
    "确认后用 pop() 移除。二次确认机制有效防止误删。"
)

doc.add_heading("3.5 成绩统计", level=2)
doc.add_paragraph(
    "包含四个子功能：各科平均分/最高分/最低分（遍历累加）、总分排序（sorted 升/降）、"
    "科目筛选（列表推导式按条件过滤）、名次排名（处理并列）。所有统计实时计算，不依赖缓存。"
)

doc.add_heading("3.6 数据持久化", level=2)
doc.add_paragraph(
    "load_data() 启动时调用，检查 data.json 是否存在，不存在返空列表，存在则 json.load 读取"
    "并用 setdefault() 补全缺失字段。save_data() 在每次操作后及退出时调用，"
    "UTF-8 编码写入，ensure_ascii=False 保证中文正常显示。"
)

# 四、拓展功能
doc.add_heading("四、拓展功能", level=1)

doc.add_heading("4.1 登录验证", level=2)
doc.add_paragraph(
    "系统启动时调用 auth.login()，预设用户名 admin、密码 123456。最多 3 次尝试，每次失败显示剩余次数，"
    "3 次均失败程序退出。采用字符串比对方式实现。"
)

doc.add_heading("4.2 成绩筛选", level=2)
doc.add_paragraph(
    "在成绩统计菜单中新增筛选选项。用户选择科目和筛选方式（大于等于/小于等于/区间）后，"
    "调用 filter_by_subject() 用列表推导式过滤，快速定位优秀学生和需关注学生。"
)

doc.add_heading("4.3 名次排名", level=2)
doc.add_paragraph(
    "calculate_ranking() 先将学生按总分降序排列，扫描同分段落统一赋排名。"
    "并列规则：两名学生同 95 分均排第 1 名，下一名为第 3 名（跳过第 2 名），符合竞赛排名规则。"
    "排名结果含名次、学号、姓名、总分、平均分。核心逻辑：\n"
    "  while i < n:\n"
    "      j = i\n"
    "      while j < n and total[j] == total[i]: j += 1\n"
    "      for k in range(i, j): ranked[k].rank = current_rank\n"
    "      current_rank += (j - i)\n"
    "      i = j"
)

# 五、程序测试
doc.add_heading("五、程序测试", level=1)
doc.add_paragraph("以下为系统各核心功能的测试用例及结果，所有测试在 PyCharm 环境运行验证：")

table = doc.add_table(rows=1, cols=4)
table.style = "Light Grid Accent 1"
for i, text in enumerate(["编号", "测试场景", "操作", "预期结果"]):
    table.rows[0].cells[i].text = text

cases = [
    ("T01", "登录验证", "admin / 123456", "登录成功"),
    ("T02", "登录失败", "3次输错密码", "提示失败，程序退出"),
    ("T03", "录入学生", "学号001，张三，85/92/78", "添加成功"),
    ("T04", "重复学号", "再录001", "提示学号已存在"),
    ("T05", "按学号查询", "查001", "显示张三，总分255"),
    ("T06", "按姓名查询", '查"张"', "模糊匹配显示张三"),
    ("T07", "查询不存在", "查999", "提示未找到"),
    ("T08", "修改信息", "改001姓名为张三丰", "修改成功"),
    ("T09", "删除确认", "删001，选Y", "删除成功"),
    ("T10", "删除取消", "删001，选N", "取消，学生保留"),
    ("T11", "成绩统计", "3名学生后查看统计", "显示各科平均最高最低"),
    ("T12", "总分排序", "降序排序", "从高到低排列"),
    ("T13", "科目筛选", "筛选数学>=90", "仅显示达标学生"),
    ("T14", "名次排名", "查看排名", "并列第1，下一名第3"),
    ("T15", "数据持久化", "录入后退出重启", "数据完整恢复"),
    ("T16", "输入校验", "输入非1-7字符", "提示输入错误"),
]
for tc in cases:
    row = table.add_row()
    for i, text in enumerate(tc):
        row.cells[i].text = text

doc.add_paragraph("")
doc.add_paragraph("以上 16 个测试用例全部通过，程序各功能正常运行，无明显 Bug。")

# 六、实验总结
doc.add_heading("六、实验总结", level=1)
doc.add_paragraph(
    "通过本次综合实验，我在 Python 编程方面取得了显著进步。在代码组织上，实践了模块化编程理念，"
    "将系统拆分为四个独立模块，职责单一、接口清晰。这种高内聚低耦合的设计方式让我深刻体会到"
    "其对代码可维护性的重要价值。在数据结构应用上，字典+列表的组合自然贴合学生信息管理需求，"
    "JSON 格式在可读性和程序对接间取得了良好平衡。"
)
doc.add_paragraph(
    "编程过程中也遇到了挑战：最初设计修改功能时所有字段必须重填，后改为回车跳过方式，大幅提升体验。"
    "名次排名中的并列处理通过 while 循环扫描同分段落统一赋排名值解决。"
)
doc.add_paragraph(
    "此次实验将课本知识真正应用到实际项目中，巩固了列表、字典、函数、文件操作等核心知识点，"
    "培养了分析需求、设计方案、编码调试、撰写文档的完整工程思维。"
    "这些能力对后续专业课程学习和未来职业发展具有重要意义。"
)

# 保存
path = r"C:\Users\LENOVO\PycharmProjects\StudentGradeSystem\实验报告.docx"
doc.save(path)
print("Report saved:", path)
