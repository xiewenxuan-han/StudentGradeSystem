# ============================================================
# 模块: data_manager.py
# 功能: 学生数据管理 — 增删改查 + JSON 文件持久化
# ============================================================

import json
import os

DATA_FILE = os.path.join(os.path.dirname(__file__), "data.json")


def load_data() -> list:
    """从 JSON 文件加载学生数据，返回学生列表"""
    if not os.path.exists(DATA_FILE):
        # 首次运行，返回空列表
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            # 确保每个学生都有必要字段
            for stu in data:
                stu.setdefault("name", "未知")
                stu.setdefault("scores", {"语文": 0, "数学": 0, "英语": 0})
            return data
    except (json.JSONDecodeError, FileNotFoundError):
        return []


def save_data(students: list):
    """保存学生数据到 JSON 文件"""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(students, f, ensure_ascii=False, indent=2)


def find_by_id(students: list, student_id: str) -> dict | None:
    """按学号查找学生，返回学生字典或 None"""
    for stu in students:
        if stu["id"] == student_id:
            return stu
    return None


def find_by_name(students: list, name: str) -> list:
    """按姓名查找学生，返回匹配的学生列表（支持模糊查询）"""
    return [stu for stu in students if name.lower() in stu["name"].lower()]


def add_student(students: list, student_id: str, name: str,
                chinese: float, math: float, english: float) -> bool:
    """添加学生，学号重复返回 False，成功返回 True"""
    if find_by_id(students, student_id):
        return False  # 学号已存在
    student = {
        "id": student_id,
        "name": name,
        "scores": {
            "语文": chinese,
            "数学": math,
            "英语": english
        }
    }
    students.append(student)
    return True


def modify_student(students: list, student_id: str,
                   name: str = None,
                   chinese: float = None,
                   math: float = None,
                   english: float = None) -> bool:
    """修改学生信息，返回是否成功"""
    stu = find_by_id(students, student_id)
    if not stu:
        return False
    if name is not None:
        stu["name"] = name
    if chinese is not None:
        stu["scores"]["语文"] = chinese
    if math is not None:
        stu["scores"]["数学"] = math
    if english is not None:
        stu["scores"]["英语"] = english
    return True


def delete_student(students: list, student_id: str) -> bool:
    """删除学生，返回是否成功"""
    for i, stu in enumerate(students):
        if stu["id"] == student_id:
            students.pop(i)
            return True
    return False


def get_total_score(student: dict) -> float:
    """计算学生总分"""
    return sum(student["scores"].values())


def get_average_score(student: dict) -> float:
    """计算学生平均分"""
    scores = student["scores"].values()
    return sum(scores) / len(scores) if scores else 0
