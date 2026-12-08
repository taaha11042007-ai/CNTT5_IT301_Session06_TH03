
# Phân tích và thiết kế: dọn đơn Pharmacity

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem danh sách | Danh sách đơn (list) | Mã đơn, trạng thái, số tiền và tổng số đơn | Chưa có đơn nào. |
| Thêm đơn | Mã đơn (str), số tiền (str) | Thêm đơn mới có trạng thái MOI | Mã đơn phải có dạng PC và 4 chữ số; Số tiền phải là số nguyên dương |
| Hủy đơn | Mã đơn (str) | Chuyển các đơn MOI trùng mã thành HUY | Không có đơn PCxxxx đang chờ |
| Bỏ đơn hủy | Danh sách đơn (list) | Xóa các đơn HUY, giữ lại MOI | Danh sách rỗng vẫn xử lý được |
| Gộp đơn trùng | Danh sách đơn (list) | Giữ lại đơn đầu tiên trong mỗi nhóm mã trùng liền nhau | Không gộp các mã giống nhau nhưng không đứng cạnh nhau |
| Đảo thứ tự | Danh sách đơn (list) | Đảo danh sách ngay trên list ban đầu | Danh sách rỗng hoặc có một đơn vẫn xử lý được |

## 2. Luồng chương trình

Chương trình bắt đầu bằng cách tạo danh sách đơn mẫu bằng make_orders().

Menu chính cho phép người dùng xem danh sách, thêm đơn, hủy đơn, dọn danh sách hoặc thoát chương trình.

Khi thêm đơn, chương trình chuẩn hóa mã đơn thành chữ hoa và loại bỏ khoảng trắng. Mã đơn phải có dạng PC theo sau bởi đúng 4 chữ số. Số tiền phải là số nguyên dương.

Khi hủy đơn, chương trình duyệt danh sách và chuyển tất cả đơn đang ở trạng thái MOI có mã tương ứng thành HUY.

Chức năng dọn danh sách có ba thao tác:
- Bỏ đơn HUY bằng cách dồn các đơn MOI về đầu danh sách rồi xóa phần đuôi.
- Gộp các đơn trùng mã đứng liền nhau bằng cách giữ lại đơn đầu tiên trong mỗi nhóm.
- Đảo danh sách bằng cách hoán đổi hai phần tử ở hai đầu.

Các thao tác xử lý danh sách đều thay đổi trực tiếp list ban đầu.

## 3. Chạy tay compact

Danh sách ban đầu:

PC1001 MOI, PC1002 HUY, PC1003 MOI, PC1003 MOI, PC1004 HUY, PC1005 MOI, PC1005 MOI, PC1005 MOI, PC1006 MOI.

Thuật toán dùng chỉ số đọc và chỉ số ghi. Khi gặp MOI, nếu vị trí đọc khác vị trí ghi thì hoán đổi hai phần tử. Mỗi lần hoán đổi có 2 phép gán vào list.

| Chỉ số đọc | Chỉ số ghi | Danh sách mã sau bước | Số lần gán |
|---:|---:|---|---:|
| 0 | 0 | PC1001, PC1002, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006 | 0 |
| 1 | 1 | PC1001, PC1002, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006 | 0 |
| 2 | 2 | PC1001, PC1003, PC1002, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006 | 2 |
| 3 | 3 | PC1001, PC1003, PC1003, PC1002, PC1004, PC1005, PC1005, PC1005, PC1006 | 4 |
| 4 | 4 | PC1001, PC1003, PC1003, PC1002, PC1004, PC1005, PC1005, PC1005, PC1006 | 4 |
| 5 | 5 | PC1001, PC1003, PC1003, PC1005, PC1004, PC1002, PC1005, PC1005, PC1006 | 6 |
| 6 | 6 | PC1001, PC1003, PC1003, PC1005, PC1005, PC1002, PC1004, PC1005, PC1006 | 8 |
| 7 | 7 | PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1004, PC1002, PC1006 | 10 |
| 8 | 8 | PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1006, PC1002, PC1004 | 12 |

Kết quả:
- Số đơn MOI được giữ lại: 7.
- Số phép gán vào list: 12.
- Hai đơn HUY được đưa về cuối danh sách.
- Thứ tự tương đối của các đơn MOI được giữ nguyên.
- Độ dài danh sách không thay đổi.

## 4. remove trong vòng lặp và dồn tại chỗ

| Cách | Số phần tử bị dịch | Big-O |
|---|---|---|
| Xóa từng phần tử bằng remove trong vòng lặp | Có thể dịch nhiều phần tử sau mỗi lần xóa, tổng số lần dịch có thể đạt O(n²) | O(n²) |
| Dồn tại chỗ bằng chỉ số đọc và ghi, sau đó xóa một lần ở cuối | Mỗi phần tử được duyệt tối đa một lần và chỉ cần ghi lại khi cần thiết | O(n) |

Dồn tại chỗ hiệu quả hơn vì chỉ duyệt danh sách một lần. Các phần tử cần giữ được ghi về phía đầu list, sau đó xóa phần đuôi đúng một lần. Cách làm này có độ phức tạp thời gian O(n), phù hợp với danh sách lớn.
