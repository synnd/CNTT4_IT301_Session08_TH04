"""Chương trình menu dòng lệnh lịch sử xem Galaxy Play. Chạy: python main.py"""
from lich_su_xem import make_history, watch, undo_last, import_old,show_history


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GALAXY PLAY - LỊCH SỬ XEM =====")
    print("1. Xem lịch sử")
    print("2. Xem một phim")
    print("3. Xóa mục vừa xem")
    print("4. Nhập mục cũ từ thiết bị khác")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    history = make_history()

    while True:
        
        show_menu()

        choice = input("Chọn chức năng (1-5): ").strip()

        try:
            if choice == "1":
                show_history(history)

            elif choice == "2":
                title = input("Tên phim: ")

                title, removed = watch(history, title)

                print(f"Đã ghi {title} vào lịch sử.")

                if removed is not None:
                    print(f"Đã bỏ mục cũ nhất: {removed}")

            elif choice == "3":
                removed = undo_last(history)
                print(f"Đã xóa mục vừa xem: {removed}")

            elif choice == "4":
                title = input("Tên mục cũ: ")

                title = import_old(history, title)

                print(f"Đã nhập {title} vào đầu lịch sử.")

            elif choice == "5":
                print("Đã thoát chương trình.")
                break

            else:
                print("Lựa chọn không hợp lệ! Vui lòng chọn từ 1 đến 5.")

        except ValueError as e:
            print(f"Lỗi: {e}")

        except IndexError as e:
            print(f"Lỗi: {e}")

if __name__ == "__main__":
    main()
