SAMPLE_STAFF = [
    ["NV01", "Nguyễn Hải", 120],
    ["NV02", "Trần Mai", 95],
    ["NV03", "Lê Phong", 150],
    ["NV04", "Phạm Quỳnh", 95],
    ["NV05", "Đỗ Khoa", 60],
]


def make_staff():
    return [s[:] for s in SAMPLE_STAFF]


def format_staff(s):
    return f"{s[0]} | {s[1]} | {s[2]} triệu"


def parse_positive(text, message):
    text = text.strip()
    if not text.isdigit() or int(text) == 0:
        raise ValueError(message)
    return int(text)


def find_staff(staff, code):
    target = code.strip().upper()
    for s in staff:
        if s[0] == target:
            return s
    return None


def add_sales(staff, code, amount_text):
    code = code.strip().upper()
    s = find_staff(staff, code)
    if s is None:
        raise ValueError(f"Không có nhân viên {code}")
    s[2] += parse_positive(str(amount_text), "Doanh số phải là số nguyên dương")
    return s


def remove_staff(staff, code):
    code = code.strip().upper()
    for i in range(len(staff)):
        if staff[i][0] == code:
            return staff.pop(i)
    raise ValueError(f"Không có nhân viên {code}")


def get_sales(s):
    return s[2]


def ranking(staff):
    return sorted(staff, key=get_sales, reverse=True)


def best_and_worst(staff):
    if not staff:
        return None, None
    best = staff[0]
    worst = staff[0]
    for s in staff[1:]:
        if s[2] > best[2]:
            best = s
        elif s[2] < worst[2]:
            worst = s
    return best, worst


def count_kpi(staff, threshold_text):
    threshold = parse_positive(str(threshold_text), "Ngưỡng KPI phải là số nguyên dương")
    count = 0
    for s in staff:
        if s[2] >= threshold:
            count += 1
    return count


def average_sales(staff):
    if not staff:
        return None
    total = 0
    for s in staff:
        total += s[2]
    return total / len(staff)