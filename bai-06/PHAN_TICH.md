# Phân tích và thiết kế: sổ quỹ Circle K

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (2 cách xem) | Chọn cách xem: "1" hoặc "2"; cách 2 nhập thêm k (nguyên dương) | Cách 1: in từng dòng giao dịch kèm số dư tích lũy. Cách 2: in k dòng mới nhất, mới nhất trước | k không phải số nguyên dương: "Lỗi: Số giao dịch phải là số nguyên dương". Chọn khác 1, 2: "Lựa chọn không hợp lệ." |
| 2 | Loại (THU/CHI, chữ hoa hay thường đều được), số tiền (nguyên dương) | "Đã ghi GD007. Số dư: 3.937.000đ" | Loại khác THU/CHI: "Lỗi: Loại giao dịch phải là THU hoặc CHI". Tiền là 0, âm, số thập phân hoặc chữ: "Lỗi: Số tiền phải là số nguyên dương". CHI lớn hơn số dư: "Lỗi: Không đủ tiền trong quỹ: số dư ..." và sổ giữ nguyên |
| 3 (2 báo cáo) | Chọn báo cáo: "1" hoặc "2" | Báo cáo 1: tổng thu, tổng chi, số dư. Báo cáo 2: top 3 khoản chi đánh số 1., 2., 3. | Chưa có khoản chi nào: "Chưa có khoản chi nào." Chọn khác 1, 2: "Lựa chọn không hợp lệ." |
| 4 | Không nhập gì | Bảng "n \| tính số dư (ms) \| getsizeof list sổ (byte)" với n = 20.000, 40.000, 80.000 | Không có bẫy |
| Menu chính, menu phụ | Một dòng chữ | Sau mỗi chức năng quay lại menu chính; chọn 5 in số dư chốt ca rồi thoát | Menu chính chọn ngoài 1-5: "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5." Menu phụ chọn sai: in thông báo rồi quay về menu chính |

## 2. Luồng chương trình

1. Tạo book = make_book().
2. Vòng lặp do-while mô phỏng bằng while True (thân lặp chạy trước, điều kiện thoát đặt cuối thân lặp): in menu, đọc một dòng chọn, phân nhánh bằng match/case (switch-case).
3. case "1": submenu xem, đọc chọn bằng match/case. "1" in book.zip(running_balances) từng dòng; "2" đọc k, in k dòng mới nhất ngược; chọn sai in cảnh báo. Về menu chính.
4. case "2": đọc loại, đọc số tiền, gọi add_tx trong try/except. Thành công in mã GD mới và số dư; thất bại in "Lỗi: ..." và sổ không đổi.
5. case "3": submenu báo cáo bằng match/case: "1" in totals, "2" in top_expenses(book, 3).
6. case "4": in bảng benchmark(SIZES).
7. case "5": in số dư chốt ca; cuối thân lặp kiểm tra, chọn "5" thì break thoát vòng lặp.
8. case _: in cảnh báo, lặp lại từ bước 2.

## 3. Hai cách tính số dư từng dòng

| Cách | Số phép cộng với n giao dịch | Big-O | Ước tính với 40.000 |
|---|---|---|---|
| Cộng lại từ đầu cho mỗi dòng | 1 + 2 + ... + n = n(n+1)/2 ≈ 800 triệu phép cộng | O(n²) | Khoảng 67 giây (đo được 67.058 ms), màn hình đứng hình |
| Một lượt duyệt | n phép cộng | O(n) | Khoảng 0,003 giây (đo được 2,8 ms) |

## 4. Số đo trên máy của bạn

Phiên bản Python, máy đo: Python 3.14, laptop i5-13420H.

| n | Tính số dư (ms) | getsizeof list sổ (byte) |
|---|---|---|
| 20.000 | 1,53 | 173.016 |
| 40.000 | 3,31 (x2,2) | 351.064 (x2,0) |
| 80.000 | 6,25 (x1,9) | 711.960 (x2,0) |

Nhận xét: n gấp đôi thì thời gian cũng gấp đôi, đúng dạng O(n) của balance (một lượt duyệt qua list). getsizeof cũng tăng đúng gấp đôi mỗi khi n gấp đôi, vì list thực chất là mảng con trỏ, mỗi phần tử chiếm 8 byte. Lưu ý getsizeof chỉ đếm mảng con trỏ bên ngoài, chưa tính các sublist của từng giao dịch; muốn đo toàn bộ sổ phải cộng getsizeof từng phần tử.
