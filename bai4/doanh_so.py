SAMPLE_STAFF = [
    ["NV01", "Nguyễn Hải", 120],
    ["NV02", "Trần Mai", 95],
    ["NV03", "Lê Phong", 150],
    ["NV04", "Phạm Quỳnh", 95],
    ["NV05", "Đỗ Khoa", 60],
]


def make_staff():
    return [staff.copy() for staff in SAMPLE_STAFF]


def find_staff(staff_list, staff_id):
    staff_id = staff_id.strip().upper()

    for staff in staff_list:
        if staff[0] == staff_id:
            return staff

    return None


def validate_positive_integer(value, field_name):
    try:
        number = int(value)

        if number <= 0 or str(number) != str(value).strip():
            return False, f"Lỗi: {field_name} phải là số nguyên dương"

        return True, number

    except (ValueError, TypeError):
        return False, f"Lỗi: {field_name} phải là số nguyên dương"


def get_staff_count(staff_list):
    return len(staff_list)


def get_sorted_staff(staff_list):
    return sorted(staff_list, key=lambda staff: -staff[2])


def update_sales(staff_list, staff_id, amount):
    staff_id = staff_id.strip().upper()

    staff = find_staff(staff_list, staff_id)

    if staff is None:
        return False, f"Lỗi: Không có nhân viên {staff_id}"

    valid, result = validate_positive_integer(amount, "Doanh số")

    if not valid:
        return False, result

    staff[2] += result

    return True, f"Đã cập nhật doanh số. Doanh số mới: {staff[2]} triệu."


def remove_staff(staff_list, staff_id):
    staff_id = staff_id.strip().upper()

    staff = find_staff(staff_list, staff_id)

    if staff is None:
        return False, f"Lỗi: Không có nhân viên {staff_id}"

    staff_list.remove(staff)

    return True, f"Đã xóa nhân viên {staff_id}."


def best_and_worst(staff_list):
    if not staff_list:
        return None, None

    best = staff_list[0]
    worst = staff_list[0]

    for staff in staff_list[1:]:
        if staff[2] > best[2]:
            best = staff

        if staff[2] < worst[2]:
            worst = staff

    return best, worst


def count_kpi(staff_list, threshold):
    valid, result = validate_positive_integer(threshold, "Ngưỡng KPI")

    if not valid:
        return False, result

    count = 0

    for staff in staff_list:
        if staff[2] >= result:
            count += 1

    return True, count


def average_sales(staff_list):
    if not staff_list:
        return None

    total = sum(staff[2] for staff in staff_list)

    return round(total / len(staff_list), 1)