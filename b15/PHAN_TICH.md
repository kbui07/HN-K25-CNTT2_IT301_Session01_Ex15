
# Phản biện mã do AI viết: báo cáo khách hàng thân thiết

## 1. Các bộ dữ liệu thử

| Bộ | Dữ liệu (buyers, min_orders) | Kết quả đúng | Kết quả của mã AI | Đúng / Sai | Sau khi sửa (hàm 1 / hàm 2) |
|---|---|---|---|---|---|
| 1 | `["KH01", "KH01"]`, 2 | `["KH01"]` | `[]` | Sai | `["KH01"]` / `["KH01"]` |
| 2 | `["kh03 ", "KH03"]`, 0 | `["KH03"]` | `["kh03 ", "KH03"]` | Sai | `["KH03"]` / `["KH03"]` |
| 3 | `["KH09", "KH02", "KH09", "KH02"]`, 1 | `["KH02", "KH09"]` | `["KH09", "KH02"]` | Sai | `["KH02", "KH09"]` / `["KH02", "KH09"]` |
| 4 | `[" kh01", "KH01", "kh01 "]`, 2 | `["KH01"]` | `[]` | Sai | `["KH01"]` / `["KH01"]` |
| 5 | `["KH05", "KH05", "KH05"]`, 3 | `["KH05"]` | `[]` | Sai | `["KH05"]` / `["KH05"]` |
| 6 | `["KH04", "KH03", "KH02"]`, 1 | `["KH02", "KH03", "KH04"]` | `[]` | Sai | `["KH02", "KH03", "KH04"]` / `["KH02", "KH03", "KH04"]` |

## 2. Các lỗi tìm được

| Lỗi | Bộ dữ liệu làm lộ lỗi | Dòng lệnh gây lỗi | Nguyên nhân |
|---|---|---|---|
| 1. Sai điều kiện ngưỡng | Bộ 1 | `buyers.count(b) > min_orders` | Dùng `>` nên khách có đúng số đơn tối thiểu không được chọn. Phải dùng `>=`. |
| 2. Không chuẩn hóa mã khách | Bộ 2 | `buyers.count(b)` | Không xóa khoảng trắng và chuyển chữ thường thành chữ hoa trước khi đếm. |
| 3. Không sắp xếp kết quả | Bộ 3 | `result.append(b)` | Kết quả được thêm theo thứ tự xuất hiện trong dữ liệu, không theo thứ tự mã khách. |

### Chạy tay lỗi 1

Dữ liệu: `["KH01", "KH01"]`, `min_orders = 2`.

| Lần duyệt | b | buyers.count(b) | Điều kiện cũ `> 2` |
|---|---|---|---|
| 1 | KH01 | 2 | Sai |
| 2 | KH01 | 2 | Sai |

Kết quả cũ là `[]`, trong khi kết quả đúng phải là `["KH01"]`.

Nguyên nhân: điều kiện phải là `>= min_orders`.

### Chạy tay lỗi 2

Dữ liệu: `["kh03 ", "KH03"]`, `min_orders = 0`.

| Mã ban đầu | Mã sau chuẩn hóa |
|---|---|
| kh03 | KH03 |
| KH03 | KH03 |

Hai mã trên cùng thuộc một khách hàng. Kết quả đúng là `["KH03"]`.

Mã AI giữ nguyên cách viết ban đầu nên trả về hai mã khác nhau.

### Chạy tay lỗi 3

Dữ liệu: `["KH09", "KH02", "KH09", "KH02"]`, `min_orders = 1`.

| Lần duyệt | Mã khách | Số đơn | Kết quả tạm thời |
|---|---|---|---|
| 1 | KH09 | 2 | KH09 |
| 2 | KH02 | 2 | KH09, KH02 |
| 3 | KH09 | 2 | Không thêm |
| 4 | KH02 | 2 | Không thêm |

Mã AI trả về `["KH09", "KH02"]`.

Kết quả đúng phải sắp xếp tăng dần thành `["KH02", "KH09"]`.

## 3. Độ phức tạp thật của mã AI

Số lần so sánh của `count()` với n đơn của n khách khác nhau:

- Vòng lặp gọi `count()` n lần.
- Mỗi lần `count()` duyệt n phần tử.
- Tổng số lần so sánh là n × n = n².

Số lần so sánh của `in result`:

- Khi thêm khách mới, list kết quả tăng dần.
- Với n khách khác nhau, tổng số lần so sánh tối đa là:

`0 + 1 + 2 + ... + (n - 1) = n(n - 1) / 2`

Big-O thời gian: O(n²).

Bộ nhớ phụ: O(n), vì list `result` có thể chứa tối đa n mã khách. Do đó giải thích O(1) của AI là sai.

Thời gian đo với 50.000 đơn: ghi kết quả thực tế sau khi chạy chương trình trên máy của mình.

## 4. Nhật ký giữ – sửa – loại bỏ

| Phần trong mã của AI | Quyết định | Lý do |
|---|---|---|
| Vòng lặp `for b in buyers` | Sửa | Vẫn duyệt từng khách nhưng phải chuẩn hóa mã trước. |
| `buyers.count(b) > min_orders` | Sửa | Dùng `>=` và đếm trên danh sách đã chuẩn hóa. |
| `b not in result` và `append` | Giữ và sửa | Vẫn dùng để tránh thêm mã trùng; sau đó sắp xếp kết quả. |
| Giá trị trả về `result` | Giữ | Kết quả vẫn là list mã khách thân thiết. |
| Lời giải thích "O(n), bộ nhớ phụ O(1)" | Loại bỏ | Không đúng với số lần duyệt và bộ nhớ thực tế. |

## 5. Giải pháp thứ hai

Ý tưởng:

- Chuẩn hóa toàn bộ mã khách.
- Sắp xếp danh sách mã khách.
- Duyệt danh sách đã sắp xếp, đếm các mã giống nhau nằm cạnh nhau.
- Nếu số lần xuất hiện đạt ngưỡng thì thêm mã vào kết quả.

Mã giả:

1. Tạo list mới chứa mã khách đã chuẩn hóa.
2. Sắp xếp list mới.
3. Duyệt từ đầu đến cuối.
4. Đếm số lần xuất hiện liên tiếp của từng mã.
5. Nếu số lần xuất hiện >= min_orders thì thêm mã vào kết quả.
6. Trả về kết quả.

| Tiêu chí | Mã AI đã sửa | Giải pháp thứ hai |
|---|---|---|
| Thời gian (Big-O) | O(n²) | O(n log n) |
| Bộ nhớ phụ (Big-O) | O(n) | O(n) |
| Thời gian đo với 50.000 đơn | Ghi số đo thực tế | Ghi số đo thực tế |
| Dễ đọc | Dễ hiểu nhưng tốn thời gian | Dễ đọc, cần hiểu cách đếm nhóm |
| Phù hợp với 100 đơn / 50.000 đơn | Phù hợp dữ liệu nhỏ | Phù hợp cả dữ liệu lớn |

Giải pháp chọn cho báo cáo quý và lý do:

Em chọn `loyal_customers_fast` vì dữ liệu có thể lên tới 50.000 đơn. Giải pháp này có độ phức tạp O(n log n), nhanh hơn cách dùng `count()` có độ phức tạp O(n²). Cả hai hàm đều không thay đổi list đầu vào.
