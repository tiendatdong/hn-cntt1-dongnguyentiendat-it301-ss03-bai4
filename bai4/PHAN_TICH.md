# PHÂN TÍCH HỆ THỐNG TGDĐ SALES BOARD CLI

## 1. Phân tích Input/Output

### Chức năng 1: Xem bảng doanh số

Input:

- Danh sách nhân viên.
- Cách xem bảng: theo thứ tự ban đầu hoặc xếp hạng.

Output:

- Mã nhân viên.
- Họ tên.
- Doanh số tháng.

Trường hợp đặc biệt:

- Bảng rỗng: in "Chưa có nhân viên nào."
- Lựa chọn menu phụ không hợp lệ: in "Lựa chọn không hợp lệ."

### Chức năng 2: Cập nhật nhân viên

Input:

- Mã nhân viên.
- Doanh số đơn mới hoặc lựa chọn xóa nhân viên.

Output:

- Cộng doanh số vào nhân viên tương ứng.
- Hoặc xóa nhân viên khỏi danh sách.

Trường hợp lỗi:

- Mã không tồn tại.
- Doanh số không phải số nguyên dương.
- Lựa chọn menu phụ không hợp lệ.

Khi dữ liệu không hợp lệ, bảng gốc không thay đổi.

### Chức năng 3: Cao nhất và thấp nhất

Input:

- Danh sách nhân viên.

Output:

- Nhân viên có doanh số cao nhất.
- Nhân viên có doanh số thấp nhất.

Nếu nhiều người bằng doanh số, chọn người đứng trước trong bảng.

Nếu bảng rỗng, in "Chưa có nhân viên nào."

### Chức năng 4: Thống kê

Input:

- Lựa chọn thống kê.
- Ngưỡng KPI nếu chọn thống kê KPI.

Output:

- Số nhân viên đạt KPI.
- Hoặc doanh số trung bình với một chữ số thập phân.

Trường hợp lỗi:

- Ngưỡng KPI không phải số nguyên dương.
- Bảng rỗng.
- Lựa chọn menu phụ không hợp lệ.

### Chức năng 5: Thoát

Output:

- Đã chốt bảng doanh số. Tạm biệt!

## 2. Luồng chương trình

1. Khởi tạo danh sách bằng make_staff().
2. Hiển thị menu chính.
3. Nhận lựa chọn từ người dùng.
4. Thực hiện chức năng tương ứng.
5. Nếu lựa chọn sai, thông báo lỗi và quay lại menu.
6. Lặp lại cho đến khi người dùng chọn 5.

## 3. So sánh sort() và sorted()

### sort()

- Sắp xếp trực tiếp danh sách ban đầu.
- Thay đổi thứ tự nhân viên trong bảng gốc.
- Không tạo danh sách mới.
- Bộ nhớ phụ thấp hơn.

### sorted()

- Trả về một danh sách mới đã sắp xếp.
- Không làm thay đổi danh sách ban đầu.
- Cần thêm O(n) bộ nhớ phụ.

### Lựa chọn

Sử dụng sorted() vì yêu cầu nghiệp vụ không cho phép thay đổi thứ tự bảng gốc.

Python sử dụng thuật toán sắp xếp ổn định nên nhân viên có doanh số bằng nhau vẫn giữ thứ tự ban đầu.

Độ phức tạp thời gian: O(n log n).

## 4. Tìm cao nhất và thấp nhất

Sử dụng một vòng lặp duyệt danh sách.

Ban đầu:

- best là nhân viên đầu tiên.
- worst là nhân viên đầu tiên.

Trong mỗi lượt:

- Nếu doanh số lớn hơn best thì cập nhật best.
- Nếu doanh số nhỏ hơn worst thì cập nhật worst.

Sử dụng dấu > và < thay vì >= và <= để giữ người đứng trước khi doanh số bằng nhau.

Độ phức tạp thời gian: O(n).

Bộ nhớ phụ: O(1).

### So sánh với cách sắp xếp

Nếu sắp xếp danh sách rồi lấy phần tử đầu và cuối:

- Thời gian: O(n log n).
- Bộ nhớ phụ: O(n) nếu dùng sorted().

Cách duyệt một lần hiệu quả hơn vì chỉ cần O(n) thời gian và O(1) bộ nhớ phụ.

## 5. Bảng độ phức tạp Big-O

Gọi n là số nhân viên.

| Chức năng                    | Thời gian  |
| ---------------------------- | ---------- |
| Xem bảng theo thứ tự ban đầu | O(n)       |
| Xếp hạng doanh số            | O(n log n) |
| Cập nhật doanh số            | O(n)       |
| Xóa nhân viên                | O(n)       |
| Tìm cao nhất và thấp nhất    | O(n)       |
| Thống kê KPI                 | O(n)       |
| Tính doanh số trung bình     | O(n)       |

## 6. Kết luận

Chương trình đáp ứng các yêu cầu quản lý doanh số:

- Xem bảng theo thứ tự ban đầu.
- Xếp hạng doanh số giảm dần.
- Cộng doanh số đơn mới.
- Xóa nhân viên nghỉ việc.
- Tìm cao nhất và thấp nhất bằng một lượt duyệt.
- Thống kê KPI và doanh số trung bình.

Chương trình đảm bảo không thay đổi thứ tự bảng gốc khi xem xếp hạng và kiểm tra dữ liệu đầu vào trước khi cập nhật.
