# Phân tích và thiết kế: lịch sử xem Galaxy Play

## 1. Input / Output

| Chức năng                   | Dữ liệu nhập (kiểu)   | Kết quả in ra khi hợp lệ    | Thông báo trong các bẫy                           |
| ----------------------------- | ------------------------- | ------------------------------- | ----------------------------------------------------- |
| Xem lịch sử                 | Lựa chọn thứ tự : str | In lịch sử và số mục       | Lựa chọn không hợp lệ                            |
| Xem một phim                 | Tên phim : str           | Ghi phim vào cuối lịch sử   | Tên phim phải có từ 1 đến 40 ký tự            |
| Xóa mục vừa xem           | Không                    | In tên phim vừa xóa          | Lịch sử xem đang trống                            |
| Nhập mục từ thiết bị cũ | Tên phim : str           | Thêm phim vào đầu lịch sử | Tên không hợp lệ hoặc lịch sử đã đủ 6 mục |

## 2. Luồng chương trình



```
BẮT ĐẦU

    Tạo danh sách liên kết đôi history
    Thêm 4 phim mẫu vào cuối danh sách

    LẶP VÔ HẠN:
        Hiển thị menu chính
        Nhập lựa chọn

        NẾU lựa chọn = 1:
            Hiển thị menu phụ
            Nhập thứ tự xem

            NẾU chọn 1:
                Duyệt từ tail theo prev
                In lịch sử mới nhất trước
            NGƯỢC LẠI NẾU chọn 2:
                Duyệt từ head theo next
                In lịch sử cũ nhất trước
            NGƯỢC LẠI:
                Thông báo lựa chọn không hợp lệ

            In số lượng mục

        NGƯỢC LẠI NẾU lựa chọn = 2:
            Nhập tên phim
            Kiểm tra tên phim

            NẾU tên không hợp lệ:
                Thông báo lỗi
            NGƯỢC LẠI:
                Thêm phim vào cuối danh sách

                NẾU size > 6:
                    Xóa node đầu tiên

                Thông báo đã ghi phim vào lịch sử

        NGƯỢC LẠI NẾU lựa chọn = 3:
            NẾU danh sách rỗng:
                Thông báo lỗi
            NGƯỢC LẠI:
                Xóa node cuối cùng
                Thông báo tên phim vừa xóa

        NGƯỢC LẠI NẾU lựa chọn = 4:
            Nhập tên mục cũ
            Kiểm tra tên phim

            NẾU tên không hợp lệ:
                Thông báo lỗi
            NGƯỢC LẠI NẾU size >= 6:
                Thông báo lịch sử đã đủ 6 mục
            NGƯỢC LẠI:
                Thêm phim vào đầu danh sách
                Thông báo đã nhập thành công

        NGƯỢC LẠI NẾU lựa chọn = 5:
            Thông báo thoát chương trình
            THOÁT VÒNG LẶP

        NGƯỢC LẠI:
            Thông báo lựa chọn không hợp lệ

KẾT THÚC
```

## 3. Sơ đồ prev, next

Chiều next: A → B → C → D

Chiều prev: D → C → B → A

- head.prev = None: Không có node đứng trước node đầu.
- tail.next = None: Không có node đứng sau node cuối.
- Mỗi node có hai liên kết prev và next.

## 4. Danh sách đơn và danh sách đôi

| Thao tác      | Danh sách đơn (Big-O) | Danh sách đôi (Big-O) | Ghi chú                                                   |
| -------------- | ------------------------ | ------------------------ | ---------------------------------------------------------- |
| Thêm đầu    | o(1)                     | o(1)                     | Cập nhật head                                            |
| Thêm cuối    | O(n)                     | o(1)                     | Danh sacshd dơn không có tail                           |
| Xóa đầu     | O(1)                     | o(1)                     | cập nhật head                                            |
| Xóa cuối     | O(n)                     | o(1)                     | Danh sách đơn có tail và prev                         |
| Duyệt xuôi   | O(n)                     | O(n)                     | đi từ head                                               |
| Duyệt ngược | O(n)                     | O(n)                     | Danh sách ddnw phải đảo ngước hoặc xử lí bổ xung |
| Tìm kiếm     | O(n)                     | O(n)                     | Phải duyệt từng node                                    |

Bộ nhớ thêm mỗi node:

- Danh sách liên kết đơn: 1 con trỏ next.
- Danh sách liên kết đôi: 2 con trỏ prev, next.
