"""Nghiệp vụ lịch sử xem của ứng dụng Galaxy Play.

Lịch sử là danh sách liên kết đôi: head là mục xem cũ nhất, tail là mục vừa xem. Giữ tối đa MAX_ITEMS mục.
Không dùng list Python để lưu lịch sử.
"""


MAX_ITEMS = 6
EMPTY_MESSAGE = "danh sách rỗng, không có phần tử để xóa"


class DNode:
    def __init__(self, value, prev=None, next=None):
        self.value = value
        self.prev = prev
        self.next = next


class WatchHistory:
    """Danh sách liên kết đôi có head, tail và size."""

    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def to_text(self):
        """Duyệt xuôi từ head."""
        parts, current = [], self.head

        while current is not None:
            parts.append(str(current.value))
            current = current.next

        return " -> ".join(parts + ["None"])

    def to_text_backward(self):
        """Duyệt ngược từ tail."""
        current = self.tail
        result = ""

        while current is not None:
            result += str(current.value) + " -> "
            current = current.prev

        return result + "None"

    def add_first(self, value):
        """Thêm node vào đầu."""
        new_node = DNode(value)

        if self.head is None:
            self.head = self.tail = new_node
        else:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node

        self.size += 1

    def add_last(self, value):
        """Thêm node vào cuối."""
        new_node = DNode(value)

        if self.tail is None:
            self.head = self.tail = new_node
        else:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node

        self.size += 1

    def remove_first(self):
        """Xóa node đầu tiên."""
        if self.head is None:
            raise IndexError(EMPTY_MESSAGE)

        value = self.head.value

        if self.head == self.tail:
            self.head = self.tail = None
        else:
            self.head = self.head.next
            self.head.prev = None

        self.size -= 1
        return value

    def remove_last(self):
        """Xóa node cuối cùng."""
        if self.tail is None:
            raise IndexError(EMPTY_MESSAGE)

        value = self.tail.value

        if self.head == self.tail:
            self.head = self.tail = None
        else:
            self.tail = self.tail.prev
            self.tail.next = None

        self.size -= 1
        return value


def make_history():
    """Tạo lịch sử mẫu."""
    history = WatchHistory()

    for title in [
        "Hành trình biển xanh",
        "Bếp nhà mình tập 3",
        "Trận cầu đỉnh cao",
        "Hoạt hình Thỏ con"
    ]:
        history.add_last(title)

    return history

# history = make_history()
# result = WatchHistory.to_text(history)
# print(result)

def check_title(text):
    """Kiểm tra và chuẩn hóa tên phim."""
    text = text.strip()

    if len(text) < 1 or len(text) > 40:
        raise ValueError("Tên phim phải có từ 1 đến 40 ký tự")

    return text


def watch(history, text):
    """Ghi phim vừa xem vào cuối lịch sử."""
    title = check_title(text)

    history.add_last(title)

    removed = None

    if history.size > MAX_ITEMS:
        removed = history.remove_first()

    return title, removed


def undo_last(history):
    """Xóa mục vừa xem."""
    if history.size == 0:
        raise ValueError("Lịch sử xem đang trống")

    return history.remove_last()


def import_old(history, text):
    """Nhập mục cũ vào đầu lịch sử."""
    title = check_title(text)

    if history.size >= MAX_ITEMS:
        raise ValueError(
            "Lịch sử đã đủ 6 mục, không nhập thêm mục cũ"
        )

    history.add_first(title)

    return title


def show_history(history):
    """Menu phụ xem lịch sử."""
    print("1. Mới nhất trước  2. Cũ nhất trước")

    choice = input("Chọn thứ tự: ").strip()

    if choice == "1":
        print(history.to_text_backward())
        print(f"{history.size} mục")

    elif choice == "2":
        print(history.to_text())
        print(f"{history.size} mục")

    else:
        print("Lựa chọn không hợp lệ!")

