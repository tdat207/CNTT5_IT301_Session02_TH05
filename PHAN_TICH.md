# Phân tích và thiết kế: nhật ký quẹt thẻ Viettel Tower

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | số lượt k (str) | k lượt gần nhất, mới nhất trước | k <= 0 hoặc không phải số báo Lỗi: Số lượt phải là số nguyên dương, k lớn hơn tổng lượt thì in hết |
| 2 | mã thẻ (str), giờ HH:MM (str) | Đã ghi lượt MÃ lúc HH:MM. Tổng n lượt. | sai mã thẻ, sai dạng giờ hoặc giờ sớm hơn lượt cuối đều báo Lỗi và giữ nguyên nhật ký |
| 3 (2 tra cứu) | chọn tra cứu (str), mã thẻ (str) | số lượt của thẻ hoặc giờ đông nhất | bằng nhau chọn giờ sớm hơn, nhật ký rỗng báo chưa có lượt |
| 4 | không nhập | bảng thời gian (ms) và tỉ lệ cho 20.000, 40.000, 80.000 | không có |
| Menu chính, menu phụ | số lựa chọn (str) | chạy chức năng tương ứng, chọn 5 thì thoát | menu chính sai: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. / menu phụ sai: Lựa chọn không hợp lệ. |

## 2. Luồng chương trình

1. Khởi tạo nhật ký mẫu bằng make_logs().
2. Vòng lặp menu đọc lựa chọn 1 đến 5.
3. Gọi hàm xử lý tương ứng (xem gần nhất, ghi mới, tra cứu, đo hiệu năng), bắt ValueError để in Lỗi.
4. Chọn 5 thì in Đã lưu nhật ký. Tạm biệt! rồi thoát.

## 3. Big-O

| Thao tác | Thời gian | Bộ nhớ phụ | Lý do |
|---|---|---|---|
| Xem k lượt gần nhất | O(k) | O(k) | chỉ lấy k phần tử từ cuối ngược lại |
| Ghi lượt quẹt mới | O(1) | O(1) | kiểm tra rồi append vào cuối list |
| Đếm lượt theo thẻ | O(n) | O(1) | duyệt hết n lượt, dùng 1 biến đếm |
| Tìm giờ đông nhất | O(n) | O(1) | duyệt 1 vòng n lượt, mảng đếm cố định 24 ô |

## 4. Số đo trên máy của bạn

Phiên bản Python, máy đo: Python 3.14, máy Windows

| n | Đếm lượt một thẻ (ms) | Giờ đông nhất (ms) |
|---|---|---|
| 20.000 | 0.28 | 0.55 |
| 40.000 | 0.64 (x2.3) | 1.54 (x2.8) |
| 80.000 | 1.51 (x2.4) | 2.42 (x1.6) |

Nhận xét:
Khi n tăng gấp đôi thì thời gian tăng khoảng 2 lần (dao động quanh 1.6 đến 2.8 lần), khớp với độ phức tạp O(n). Không nên kết luận từ 1 lần chạy vì máy còn chạy các tiến trình nền khác làm thời gian lúc nhanh lúc chậm, đo lặp nhiều lần bằng timeit rồi lấy trung bình sẽ ổn định hơn.
