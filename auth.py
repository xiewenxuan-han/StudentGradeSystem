# ============================================================
# 模块: auth.py (拓展功能 - 登录验证)
# 功能: 管理员登录，3次机会，失败退出
# ============================================================

# 预设管理员账号（可自行修改）
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "123456"
MAX_ATTEMPTS = 3


def login() -> bool:
    """管理员登录验证，最多3次尝试，成功返回 True"""
    print("\n" + "=" * 48)
    print("  学生成绩管理系统 - 管理员登录")
    print("=" * 48)

    for attempt in range(1, MAX_ATTEMPTS + 1):
        print(f"\n第 {attempt}/{MAX_ATTEMPTS} 次尝试")
        username = input("用户名: ").strip()
        password = input("密  码: ").strip()

        if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
            print("\n✅ 登录成功，欢迎使用！\n")
            return True
        else:
            remaining = MAX_ATTEMPTS - attempt
            if remaining > 0:
                print(f"❌ 用户名或密码错误，还剩 {remaining} 次机会")
            else:
                print("❌ 登录失败次数过多，系统退出。")
    return False
