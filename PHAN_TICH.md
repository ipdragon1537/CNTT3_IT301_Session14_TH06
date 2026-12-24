# Phân tích và thiết kế: giỏ hàng Hasaki

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| --- | --- | --- | --- |
| 1. Xem giỏ | str | `SKU xSỐ, ...` theo thứ tự thêm | Không có |
| 2. Thêm | str | `Giỏ có <SKU> x<SỐ>.` (gộp trùng giữ vị trí) | `Lỗi: Dòng sản phẩm sai dạng: <dòng>`; `Lỗi: Mỗi sản phẩm tối đa 50 cái: <SKU>` |
| 3. Bỏ | str | `Đã bỏ <số lượng> sản phẩm.` | `Lỗi: Giỏ không có <SKU>` |
| 4. Dán nhiều dòng | str | `Đã gộp <số dòng> dòng. Giỏ có <số SKU> sản phẩm.` | `Lỗi: Dòng sản phẩm sai dạng: <dòng>` hoặc `...tối đa 50 cái: <SKU>` (giỏ không đổi) |
| 5. Đo bộ nhớ | str | In tiêu đề n | list (byte) | set (byte) | dict (byte) và 3 dòng tương ứng với n = 1000, 10000, 100000 | Không có |
| 6. Thoát / Sai | str | `Đã lưu giỏ hàng. Tạm biệt!` | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6` |

## 2. Luồng chương trình

Khởi tạo cart = {"SRM0101": 2, "TONER22": 1}.

Lặp vô hạn: gọi show_menu(), đọc lựa chọn người dùng.

Rẽ nhánh theo lựa chọn 1–6:

    1: duyệt cart.items() theo thứ tự chèn để in giỏ.

    2: gọi add_item(cart, line) trong khối try/except ValueError.

    3: gọi remove_item(cart, sku_text) trong khối try/except ValueError.

    4: gọi merge_lines(cart, pasted) trong khối try/except ValueError (hàm tách ;, kiểm tra toàn bộ dòng và giới hạn 50 trước khi ghi vào cart).

    5: gọi memory_report(SIZES) và in từng hàng.

    6: in lời chào tạm biệt và break.

Khác: in thông báo lựa chọn không hợp lệ.

## 3. Số đo bộ nhớ trên máy của bạn

| n | list (byte) | set (byte) | dict (byte) |
| --- | --- | --- | --- |
| 1000 | 8856 | 32984 | 26032 |
| 10000 | 85176 | 524504 | 207616 |
| 100000 | 800984 | 4194520 | 3844864 |

## 4. Dict so với list các cặp

Dict (SKU -> số lượng): dùng bảng băm (hash table) nên tìm kiếm, kiểm tra trùng và cập nhật số lượng mất trung bình O(1) cho mỗi lần thêm.

List các cặp [(SKU, số lượng), ...]: mỗi lần thêm phải duyệt tuyến tính để kiểm tra trùng, độ phức tạp O(k) với k là số sản phẩm hiện có trong giỏ; với giỏ sỉ hàng chục nghìn thao tác sẽ thành O(n·k) (mất vài giây).

## 5. Đánh đổi bộ nhớ và tốc độ

Với n = 100.000, dict tốn khoảng ~4,8 lần bộ nhớ vùng chứa của list (và set tốn khoảng ~5,2 lần) do bảng băm phải chừa các ô trống để giảm xung đột (hệ số tải thấp).

Rất đáng để đánh đổi: phần chênh lệch vài MB RAM là rất nhỏ so với bộ nhớ máy hiện đại, trong khi thời gian xử lý giỏ sỉ 100.000 lượt thêm giảm từ vài giây xuống dưới 0,2 giây.
