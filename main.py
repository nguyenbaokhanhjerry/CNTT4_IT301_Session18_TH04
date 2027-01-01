"""Chương trình menu dòng lệnh bảng kê bưu phẩm Viettel Post. Chạy: python main.py"""
from bang_ke import make_offices, add_parcel, merge_all, in_window


def show_menu():
    """In menu chính."""
    print()
    print("===== VIETTEL POST - BẢNG KÊ BƯU PHẨM =====")
    print("1. Xem các bưu cục")
    print("2. Nhận bưu phẩm")
    print("3. Xem bảng kê chung")
    print("4. Xem bưu phẩm trong khung giờ")
    print("5. Thoát")


def show_rows(rows):
    """In danh sách bưu phẩm."""
    for k, (time, code) in enumerate(rows, 1):
        print("%d. %s | %s" % (k, time, code))


def main():
    offices = make_offices()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ")

        if choice == "1":
            for i, office in enumerate(offices, 1):
                print("%d. %s: %d bưu phẩm" % (
                    i, office[0], len(office[1])
                ))

        elif choice == "2":
            try:
                office_number = int(input("Bưu cục số: "))
                code = input("Mã bưu phẩm: ")
                time = input("Giờ nhận (HH:MM): ")

                office_name = add_parcel(
                    offices, office_number, code, time
                )

                print("Đã nhận %s tại bưu cục %s" % (
                    code.strip().upper(), office_name
                ))

            except ValueError as error:
                print("Lỗi:", error)

        elif choice == "3":
            rows, count = merge_all(offices)
            show_rows(rows)
            print("Tổng %d bưu phẩm, %d phép so sánh" % (
                len(rows), count
            ))

        elif choice == "4":
            try:
                start_time = input("Giờ bắt đầu (HH:MM): ")
                end_time = input("Giờ kết thúc (HH:MM): ")

                rows = in_window(offices, start_time, end_time)

                if len(rows) == 0:
                    print("Không có bưu phẩm trong khung giờ này")
                else:
                    show_rows(rows)

            except ValueError as error:
                print("Lỗi:", error)

        elif choice == "5":
            print("Đã thoát chương trình.")
            break

        else:
            print("Lỗi: Chức năng phải là 1, 2, 3, 4 hoặc 5")


if __name__ == "__main__":
    main()