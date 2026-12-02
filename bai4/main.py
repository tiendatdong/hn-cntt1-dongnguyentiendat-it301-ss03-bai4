from doanh_so import (
    make_staff,
    find_staff,
    get_sorted_staff,
    update_sales,
    remove_staff,
    best_and_worst,
    count_kpi,
    average_sales
)


def show_menu():
    print("\n===== TGDĐ QUẬN 7 - DOANH SỐ THÁNG =====")
    print("1. Xem bảng doanh số")
    print("2. Cập nhật nhân viên")
    print("3. Cao nhất và thấp nhất")
    print("4. Thống kê")
    print("5. Thoát")


def show_staff(staff_list):
    if not staff_list:
        print("Chưa có nhân viên nào.")
        return

    for index, staff in enumerate(staff_list, 1):
        print(
            f"{index}. {staff[0]} | {staff[1]} | "
            f"{staff[2]} triệu"
        )


def handle_show_staff(staff_list):
    if not staff_list:
        print("Chưa có nhân viên nào.")
        return

    print("1. Theo thứ tự trong bảng  2. Xếp hạng doanh số")

    choice = input("Chọn cách xem: ").strip()

    if choice == "1":
        show_staff(staff_list)

    elif choice == "2":
        ranked_staff = get_sorted_staff(staff_list)
        show_staff(ranked_staff)

    else:
        print("Lựa chọn không hợp lệ.")


def handle_update_staff(staff_list):
    if not staff_list:
        print("Chưa có nhân viên nào.")
        return

    print("1. Cộng doanh số đơn mới  2. Xóa nhân viên nghỉ việc")

    choice = input("Chọn thao tác: ").strip()

    if choice == "1":
        staff_id = input("Mã nhân viên: ").strip().upper()
        amount = input("Doanh số đơn mới (triệu): ")

        success, message = update_sales(
            staff_list,
            staff_id,
            amount
        )

        print(message)

    elif choice == "2":
        staff_id = input("Mã nhân viên: ").strip().upper()

        success, message = remove_staff(
            staff_list,
            staff_id
        )

        print(message)

    else:
        print("Lựa chọn không hợp lệ.")


def handle_best_and_worst(staff_list):
    if not staff_list:
        print("Chưa có nhân viên nào.")
        return

    best, worst = best_and_worst(staff_list)

    print(
        f"Cao nhất: {best[0]} | {best[1]} | "
        f"{best[2]} triệu"
    )

    print(
        f"Thấp nhất: {worst[0]} | {worst[1]} | "
        f"{worst[2]} triệu"
    )


def handle_statistics(staff_list):
    if not staff_list:
        print("Chưa có nhân viên nào.")
        return

    print("1. Số nhân viên đạt KPI  2. Doanh số trung bình")

    choice = input("Chọn thống kê: ").strip()

    if choice == "1":
        threshold = input("Ngưỡng KPI (triệu): ")

        success, result = count_kpi(staff_list, threshold)

        if success:
            print(
                f"Đạt KPI {int(threshold)} triệu: "
                f"{result}/{len(staff_list)} nhân viên."
            )
        else:
            print(result)

    elif choice == "2":
        result = average_sales(staff_list)

        print(
            f"Doanh số trung bình: "
            f"{result:.1f}".replace(".", ",") + " triệu"
        )

    else:
        print("Lựa chọn không hợp lệ.")


def main():
    staff_list = make_staff()

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            handle_show_staff(staff_list)

        elif choice == "2":
            handle_update_staff(staff_list)

        elif choice == "3":
            handle_best_and_worst(staff_list)

        elif choice == "4":
            handle_statistics(staff_list)

        elif choice == "5":
            print("Đã chốt bảng doanh số. Tạm biệt!")
            break

        else:
            print(
                "Lựa chọn không hợp lệ, "
                "vui lòng nhập số từ 1 đến 5."
            )


if __name__ == "__main__":
    main()