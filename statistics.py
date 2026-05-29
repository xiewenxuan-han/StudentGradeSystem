# ============================================================
# 模块: statistics.py
# 功能: 成绩统计 — 平均分/最高最低/排序/筛选/排名
# ============================================================

from data_manager import get_total_score


def subject_average(students: list) -> dict:
    """计算各科平均分，返回 {"语文": avg, "数学": avg, "英语": avg}"""
    if not students:
        return {"语文": 0, "数学": 0, "英语": 0}
    result = {}
    for subject in ["语文", "数学", "英语"]:
        total = sum(stu["scores"][subject] for stu in students)
        result[subject] = round(total / len(students), 2)
    return result


def subject_max(students: list) -> dict:
    """各科最高分"""
    if not students:
        return {"语文": 0, "数学": 0, "英语": 0}
    result = {}
    for subject in ["语文", "数学", "英语"]:
        result[subject] = max(stu["scores"][subject] for stu in students)
    return result


def subject_min(students: list) -> dict:
    """各科最低分"""
    if not students:
        return {"语文": 0, "数学": 0, "英语": 0}
    result = {}
    for subject in ["语文", "数学", "英语"]:
        result[subject] = min(stu["scores"][subject] for stu in students)
    return result


def total_average(students: list) -> float:
    """全班总分平均分"""
    if not students:
        return 0.0
    return round(sum(get_total_score(s) for s in students) / len(students), 2)


def sort_by_total(students: list, reverse: bool = True) -> list:
    """按总分排序，reverse=True 降序，False 升序。返回新列表，不修改原数据"""
    return sorted(students, key=get_total_score, reverse=reverse)


def filter_by_subject(students: list, subject: str,
                      min_score: float = None,
                      max_score: float = None) -> list:
    """按科目成绩筛选学生
    参数:
        subject: "语文"/"数学"/"英语"
        min_score: 最低分（含），None 表示不限
        max_score: 最高分（含），None 表示不限
    """
    result = students[:]
    if min_score is not None:
        result = [s for s in result if s["scores"][subject] >= min_score]
    if max_score is not None:
        result = [s for s in result if s["scores"][subject] <= max_score]
    return result


def calculate_ranking(students: list) -> list:
    """计算排名，返回带 rank 字段的列表（处理并列）
    并列规则: 同为95分排第1，下一名为第3名（非第2名）
    """
    sorted_list = sort_by_total(students, reverse=True)
    ranked = []
    current_rank = 1
    i = 0
    while i < len(sorted_list):
        # 找出相同分数的范围
        j = i
        while j < len(sorted_list) and get_total_score(sorted_list[j]) == get_total_score(sorted_list[i]):
            j += 1
        # 给这个分数段的所有学生赋相同排名
        for k in range(i, j):
            student_copy = dict(sorted_list[k])
            student_copy["rank"] = current_rank
            student_copy["total"] = get_total_score(sorted_list[k])
            student_copy["average"] = round(student_copy["total"] / 3, 2)
            ranked.append(student_copy)
        current_rank += (j - i)  # 排名跳过并列人数
        i = j
    return ranked
