# Phân tích và thiết kế: bảng kê bưu phẩm Viettel Post

## 1. Input / Output

| Chức năng         | Dữ liệu nhập                | Kết quả                            |
| ------------------- | ------------------------------ | ------------------------------------ |
| 1. Xem bưu cục    | Không có                     | In tên và số bưu phẩm           |
| 2. Nhận bưu phẩm | Số bưu cục, mã, giờ nhận | Thêm bưu phẩm nếu hợp lệ       |
| 3. Xem bảng kê    | Không có                     | In danh sách và số phép so sánh |
| 4. Lọc theo giờ   | Giờ bắt đầu, kết thúc    | In bưu phẩm trong khoảng giờ     |
| 5. Thoát           | Không có                     | Kết thúc chương trình           |

Các lỗi cần kiểm tra: sai số bưu cục, sai mã, mã trùng, sai giờ, giờ nhận sớm hơn bưu phẩm cuối và khung giờ bị ngược.

## 2. Luồng chương trình

- Tạo dữ liệu bằng make_offices().
- Hiển thị menu.
- Chọn 1: in tên và số bưu phẩm từng bưu cục.
- Chọn 2: nhập và kiểm tra thông tin, sau đó thêm bưu phẩm.
- Chọn 3: gọi merge_all(), in bảng kê và số phép so sánh.
- Chọn 4: nhập khoảng giờ và lọc bưu phẩm.
- Chọn 5: thoát chương trình.
- Nếu nhập sai thì in lỗi và quay lại menu.

## 3. Trộn lần lượt: giải thuật, lưu đồ, chạy tay

merge_two():

1. Tạo danh sách kết quả rỗng.
2. Dùng hai biến i, j để duyệt hai danh sách.
3. So sánh giờ nhận của hai bưu phẩm.
4. Đưa bưu phẩm có giờ nhỏ hơn vào kết quả.
5. Nếu cùng giờ thì lấy phần tử bên trái trước.
6. Thêm các phần tử còn lại và trả kết quả cùng số phép so sánh.

merge_all():

1. Tạo kết quả rỗng, số phép so sánh bằng 0.
2. Duyệt từng bưu cục.
3. Gọi merge_two() để trộn với kết quả hiện tại.
4. Cộng số phép so sánh.
5. Trả về danh sách chung và tổng số phép so sánh.

Lưu đồ:

```
Bắt đầu
   |
Tạo kết quả rỗng
   |
Duyệt từng bưu cục
   |
Gọi merge_two()
   |
Cộng số phép so sánh
   |
Còn bưu cục?
  / \
Có   Không
 |     |
Trộn  Trả kết quả
tiếp   |
       Kết thúc
```

Chạy tay theo dữ liệu mẫu:

| Lần trộn  | Số phép so sánh | Tổng |
| ----------- | ------------------ | ----- |
| Bưu cục 1 | 0                  | 0     |
| Bưu cục 2 | 4                  | 4     |
| Bưu cục 3 | 7                  | 11    |

Tổng cộng có 11 phép so sánh.

## 4. Quy định cùng giờ

Trong merge_two() sử dụng điều kiện:

```
if left[i][0] <= right[j][0]:
```

Dấu <= giúp phần tử bên trái được lấy trước nếu hai bưu phẩm cùng giờ.

merge_all() trộn các bưu cục theo thứ tự ban đầu nên bưu cục đứng trước sẽ được ưu tiên khi cùng giờ.

Ví dụ: VP1001 của Cầu Giấy và VP1002 của Hà Đông cùng lúc 07:10. VP1001 được xếp trước.

## 5. Chi phí khi có k bưu cục

Giả sử có k bưu cục, mỗi bưu cục có m bưu phẩm.

Số phần tử được chép qua các lần trộn:

```
m + 2m + 3m + ... + (k - 1)m
```

Chi phí chép có độ lớn khoảng O(k² × m).

Cách cải thiện là trộn các bưu cục theo từng cặp, sau đó tiếp tục trộn các kết quả theo từng cặp. Cách này giảm số lần chép lại phần tử.
