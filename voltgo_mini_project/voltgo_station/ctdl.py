"""Phần 1 (AI-0): thư viện cấu trúc dữ liệu tuyến tính của VoltGo.

LinkedQueue và LinkedStack lưu dữ liệu bằng các Node nối nhau; không dùng list hay collections.deque bên trong.
"""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedQueue:
    """Hàng đợi: vào ở cuối (tail), ra ở đầu (head)."""

    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def is_empty(self):
        """Có sẵn."""
        return self.head is None

    def peek(self):
        """Có sẵn. Giá trị ở đầu hàng, không lấy ra."""
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        return self.head.value

    def to_list(self):
        """Có sẵn. List các giá trị từ đầu đến cuối hàng."""
        ket_qua = []
        current = self.head
        while current is not None:
            ket_qua.append(current.value)
            current = current.next
        return ket_qua

    def enqueue(self, value):
        """Thêm value vào cuối hàng, O(1)."""
        # HOAN_THIEN
        node = Node(value)
        if self.tail is None:
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node

    def dequeue(self):
        """Lấy và trả về giá trị ở đầu hàng, O(1). Rỗng báo IndexError("hàng đợi rỗng")."""
        # HOAN_THIEN
        pass

    def size(self):
        """Số phần tử, O(1)."""
        # HOAN_THIEN
        return self._size

    def roi_hang(self, value):
        """Bỏ node đầu tiên có giá trị value, trả True; không có thì trả False, hàng giữ nguyên."""
        # HOAN_THIEN
        prev = None
        curr = self.head
        while curr is not None:
            if curr.value == value:
                if prev is None: #Xóa node đầu
                    self.head = curr.next
                else:
                    prev.next = curr.next  #Xóa node ở giữa hoặc ở cuối
                if curr is self.tail: #Kiểm tra có phải xóa node ở đuôi hay không?
                    self.tail = prev  # Phải dịch tail lên phần tử trước đó
                # curr.next = None # Nghi vấn thừa  - Đúng: Xóa đi
                self._size -= 1
                if self._size == 0:  # Chỉ có 1 node và xóa node đi rồi thì đầu và đuôi đều là None
                    self.head = None
                    self.tail = None
                return True
            prev = curr
            curr = curr.next
        return False

    def view(self):
            if self.head is Node:
                return ""
            cur = self.head
            while cur is not None:
                print(cur.value)
                cur = cur.next


class LinkedStack:
    """Ngăn xếp: thêm và lấy ở đầu danh sách liên kết (head là đỉnh)."""

    def __init__(self):
        self.head = None
        self._size = 0

    def is_empty(self):
        """Có sẵn."""
        return self.head is None

    def push(self, value):
        """Đặt value lên đỉnh, O(1)."""
        # HOAN_THIEN
        pass

    def pop(self):
        """Lấy và trả về giá trị ở đỉnh, O(1). Rỗng báo IndexError("ngăn xếp rỗng")."""
        # HOAN_THIEN
        pass

    def peek(self):
        """Giá trị ở đỉnh, không lấy ra. Rỗng báo IndexError("ngăn xếp rỗng")."""
        # HOAN_THIEN
        pass

    def size(self):
        """Số phần tử, O(1)."""
        # HOAN_THIEN
        pass

    def clear(self):
        """Bỏ hết phần tử, O(1)."""
        # HOAN_THIEN
        pass

    


# Check my_test:
queue = LinkedQueue() # Đang rỗng

assert(queue.roi_hang("Node 1") == False) # Không có gì để xóa
queue.enqueue("Node 1")
queue.enqueue("Node 2")
queue.enqueue("Node 3")
# assert(queue.roi_hang("Node 1") == True)
# assert(queue.is_empty() == True)

queue.roi_hang("Node 3")
queue.view()
