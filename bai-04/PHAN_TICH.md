#1. Input và Output của từng chức năng
Chức năng 1: Xem bảng doanh số
- **Input:** Lựa chọn cách xem (1: theo thứ tự bảng, 2: xếp hạng giảm dần).
- **Output:** In danh sách nhân viên kèm số thứ tự.
- Nếu chọn 1, hiển thị theo thứ tự ban đầu.
- Nếu chọn 2, sắp xếp doanh số từ cao xuống thấp. Nếu doanh số bằng nhau thì giữ thứ tự nhân viên trong bảng gốc.
- **Xử lý lỗi:** Nếu bảng rỗng, in `Chưa có nhân viên nào.`. Nếu chọn sai menu phụ, in `Lựa chọn không hợp lệ.`.
Chức năng 2: Cập nhật nhân viên
- **Input:** Lựa chọn thao tác (1: cộng doanh số, 2: xóa nhân viên), mã nhân viên và doanh số cộng thêm nếu chọn 1.
- **Output:**
  - Chọn 1: Cộng doanh số và in thông tin nhân viên sau khi cập nhật.
  - Chọn 2: Xóa nhân viên và in số nhân viên còn lại.
- **Xử lý lỗi:** Nếu mã nhân viên không tồn tại hoặc doanh số cộng thêm không phải số nguyên dương, báo `ValueError`, in `Lỗi: <thông báo>` và giữ nguyên bảng. Nếu chọn sai menu phụ, in `Lựa chọn không hợp lệ.`.
Chức năng 3: Tìm doanh số cao nhất và thấp nhất
- **Input:** Danh sách nhân viên.
- **Output:** In hai dòng `Cao nhất: ...` và `Thấp nhất: ...`.
- Nếu có nhiều người bằng doanh số cao nhất hoặc thấp nhất thì lấy người đứng trước trong bảng gốc.
- **Xử lý lỗi:** Nếu bảng rỗng, in `Chưa có nhân viên nào.`.
Chức năng 4: Thống kê
- **Input:** Lựa chọn thống kê (1: đếm nhân viên đạt KPI, 2: tính doanh số trung bình), ngưỡng KPI nếu chọn 1.
- **Output:**
  - Chọn 1: In `Đạt KPI <ngưỡng> triệu: <số người>/<tổng nhân viên> nhân viên.`
  - Chọn 2: In doanh số trung bình với một chữ số thập phân và dùng dấu phẩy, ví dụ `104,0 triệu`.
- **Xử lý lỗi:** Nếu bảng rỗng, in `Chưa có nhân viên nào.` và không thực hiện phép chia. Nếu ngưỡng KPI không phải số nguyên dương, báo `ValueError` và in `Lỗi: Ngưỡng KPI phải là số nguyên dương`. Nếu chọn sai menu phụ, in `Lựa chọn không hợp lệ.`.
 2. Luồng chương trình
1. Gọi `make_staff()` để tạo bảng doanh số mẫu.
2. Sử dụng vòng lặp `while True`, gọi `show_menu()` để hiển thị menu.
3. Nhận lựa chọn của người dùng.
4. Rẽ nhánh:
   - `1`: Xem bảng doanh số.
   - `2`: Cập nhật hoặc xóa nhân viên.
   - `3`: Tìm nhân viên có doanh số cao nhất và thấp nhất.
   - `4`: Thống kê KPI hoặc doanh số trung bình.
   - `5`: In `Đã chốt bảng doanh số. Tạm biệt!` và thoát.
5. Nếu nhập sai, in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi quay lại menu.
 3. Xếp hạng nên dùng sort hay sorted?
- `sort()` sắp xếp trực tiếp trên danh sách ban đầu, làm thay đổi thứ tự bảng gốc.
- `sorted()` tạo ra một danh sách mới, không làm thay đổi bảng gốc và giữ thứ tự ban đầu nếu doanh số bằng nhau.
- Vì cần giữ nguyên thứ tự chấm công ban đầu nên chọn `sorted()` để xếp hạng.
- Độ phức tạp thời gian: **O(n log n)**. Bộ nhớ phụ: **O(n)** do tạo danh sách mới.
 4. Tìm doanh số cao nhất và thấp nhất trong một lượt
**Cách duyệt một lượt:**
- Dùng hai biến `best` và `worst` để lưu nhân viên có doanh số cao nhất và thấp nhất.
- Duyệt danh sách một lần để cập nhật hai biến.
- Khi doanh số bằng nhau, không thay đổi biến đang lưu để giữ người đứng trước.
- Độ phức tạp thời gian: **O(n)**, bộ nhớ phụ: **O(1)**.
**So với cách sắp xếp rồi lấy đầu và cuối:**
- Sắp xếp tốn **O(n log n)** thời gian.
- Nếu dùng `sorted()` để không thay đổi bảng gốc thì cần thêm **O(n)** bộ nhớ.
- Vì vậy, duyệt một lượt phù hợp hơn khi chỉ cần tìm người cao nhất và thấp nhất, đặc biệt khi số lượng nhân viên lớn.