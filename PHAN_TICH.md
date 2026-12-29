# Phân tích và thiết kế: cước taxi Vinasun

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem bảng cước | không | 4 dòng bậc của loại xe đang chọn | không |
| Chọn loại xe | chuỗi `4` hoặc `7` | `Đang tính cho xe <4/7> chỗ` | `Lỗi: Loại xe phải là 4 hoặc 7`, giữ xe cũ |
| Một chuyến | quãng đường (chuỗi) | `<km> \| bậc <b> \| <cước>` | `0`, `1000`, `12.55`, `1,5`, `5.`, chữ: `Lỗi: Quãng đường phải từ 0.1 đến 999.9 km, tối đa một chữ số thập phân`. 1, 10, 30 km thuộc bậc dưới |
| Nhiều chuyến | chuỗi cách nhau bằng `;` | từng chuyến và `Tổng <n> chuyến: <cước>` | `Lỗi: Chuyến thứ <k>: <lỗi>` (không in chuyến nào); `Lỗi: Chưa nhập chuyến nào`; 100.000 chuyến trong 2 giây |
| Thoát | không | `Tạm biệt!` | |

Chọn sai ở menu chính: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`

## 2. Luồng chương trình và menu phụ

    xe = "4"
    lặp:
        in menu, đọc lựa chọn
        1: in bảng cước
        2: đọc loại xe -> check_car -> đổi xe
        3: đọc km -> parse_km -> tier_of, fare -> in
        4: đọc danh sách -> many_trips (đúng hết mới trả kết quả) -> in và cộng tổng
        5: chào, thoát
        khác: báo lựa chọn không hợp lệ
        nếu có ValueError: in "Lỗi: ..." và quay lại menu

## 3. bisect_left hay bisect_right: bảng bậc

`LIMITS = [10, 100, 300]`, bậc đếm từ 1.

| km | 0,1 km | bisect_left | bisect_right |
|---|---|---|---|
| 1 | 10 | bậc 1 | bậc 2 |
| 1.1 | 11 | bậc 2 | bậc 2 |
| 10 | 100 | bậc 2 | bậc 3 |
| 10.1 | 101 | bậc 3 | bậc 3 |
| 30 | 300 | bậc 3 | bậc 4 |
| 30.1 | 301 | bậc 4 | bậc 4 |

Chọn `bisect_left`: giá trị đúng bằng ngưỡng được xếp vào bậc dưới, đúng quy tắc "đến".

## 4. Cước lũy tiến: giải thuật, chạy tay 12.5 km

1. `tổng = 0`, `đầu bậc = 0`.
2. Lần lượt từng bậc: nếu quãng đường không vượt đầu bậc thì dừng.
3. Phần trong bậc = `min(quãng đường, cuối bậc) - đầu bậc`; cộng `phần * đơn giá // 10`.
4. `đầu bậc = cuối bậc`.

Chuyến 12.5 km (125), xe 4 chỗ:

| Bậc | Phần (0,1 km) | Đơn giá | Tiền | Cộng dồn |
|---|---|---|---|---|
| 1 | 10 | 12.000 | 12.000 | 12.000 |
| 2 | 90 | 15.800 | 142.200 | 154.200 |
| 3 | 25 | 13.600 | 34.000 | 188.200 |

Lưu theo 0,1 km bằng số nguyên vì số thực nhị phân không biểu diễn chính xác nhiều số thập phân
(ví dụ `0.1 + 0.2 != 0.3`), dễ làm lệch tiền hoặc lệch ở ngưỡng.

## 5. Thêm bậc mới; Big-O

Chỉ cần thêm một ngưỡng vào `LIMITS` và một đơn giá vào mỗi danh sách trong `RATES`. `tier_of`, `fare`
và bảng cước không phải sửa. Với chuỗi `if … elif` thì phải sửa thêm nhánh ở mọi hàm có tra bậc.

Với m ngưỡng: tra bậc O(log m), tính một chuyến O(m), n chuyến O(n·m). Ở đây m = 3 nên n chuyến là O(n).