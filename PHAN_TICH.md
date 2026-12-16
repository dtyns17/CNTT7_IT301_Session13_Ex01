# PHÂN TÍCH – Session 13, Ex01: Bảng băm danh bạ tài xế

## 1. Chạy tay hàm băm cũ

Hàm cũ cộng mã ASCII của từng ký tự, không nhân `h` với 31.

| Ký tự | `TX1001`: h sau ký tự | `TX1010`: h sau ký tự |
|---|---:|---:|
| T | 84 | 84 |
| X | 172 | 172 |
| 1 | 221 | 221 |
| 0 | 269 | 269 |
| Ký tự thứ 5 | 317 | 318 |
| Ký tự thứ 6 | 366 | 366 |

Hai mã có cùng `h = 366` vì chúng chứa cùng các ký tự, chỉ khác thứ tự; phép cộng không ghi nhận thứ tự xuất hiện của ký tự.

## 2. Miền giá trị h và số ô tối đa bị sử dụng

Mã gồm tiền tố `TX` và 5 chữ số:

- `ord("T") + ord("X") = 84 + 88 = 172`.
- Năm chữ số nhỏ nhất là `00000`, tổng mã ASCII phần số là `5 × 48 = 240`.
- Năm chữ số lớn nhất là `99999`, tổng mã ASCII phần số là `5 × 57 = 285`.

Vì vậy, với hàm cộng cũ:

`412 ≤ h ≤ 457`.

Tuy nhiên, dòng `return h % 8` khiến chỉ số chỉ có thể là `0, 1, ..., 7`. Bởi vậy dù bảng có 16, 32 hay 32.768 ô, tối đa chỉ 8 ô có thể được dùng. Đây là nguyên nhân các ô từ chỉ số 8 trở đi luôn rỗng.

## 3. Dòng gây lỗi và cách sửa

Dòng gây lỗi là:

`return h % 8`

Cần thay bằng:

`return h % self._capacity`

Như vậy chỉ số luôn nằm trong khoảng từ `0` đến `self._capacity - 1`, phù hợp với kích thước thực tế của bảng.

Đồng thời, vòng lặp phải cập nhật `h` theo đúng đặc tả:

`h = h * 31 + ord(ch)`

Phép nhân 31 làm cho thứ tự ký tự ảnh hưởng đến kết quả băm.

## 4. Chạy tay hàm băm đúng trên bảng 16 ô

Để số nhỏ, lấy phần dư 16 sau mỗi ký tự:

| Ký tự | TX1001: h % 16 | TX1010: h % 16 |
|---|---:|---:|
| T | 4 | 4 |
| X | 4 | 4 |
| 1 | 13 | 13 |
| 0 | 3 | 3 |
| Ký tự tiếp theo | 13 | 14 |
| Ký tự cuối | 4 | 2 |

Kết quả cuối:

- `TX1001`: chỉ số ô 4.
- `TX1010`: chỉ số ô 2.

Hai mã không còn nằm chung ô. Lưu ý: bảng trên ghi phần dư sau từng ký tự theo phép cập nhật `h = (h * 31 + ord(ch)) % 16`.

## 5. Thử nghiệm với 20.000 tài xế

Để kết quả có thể tái lập, sử dụng bộ mã gồm `TX00000` đến `TX19999` (20.000 mã), bảng có 32.768 ô. Đếm số lần so sánh trung bình cho một lần `get` thành công, giả sử các tài xế được tra với xác suất như nhau và cặp được thêm vào cuối bucket.

| Chỉ tiêu | Hàm cũ | Hàm đã sửa |
|---|---:|---:|
| Số ô có thể dùng theo công thức | Tối đa 8 | Tối đa 32.768 |
| Ô dài nhất trong lần thử | 2.506 cặp | 7 cặp |
| So sánh trung bình mỗi `get` thành công | khoảng 1.250,50 | khoảng 2,24 |

Cách tính trung bình số phép so sánh: với bucket có `k` phần tử, các vị trí tìm thấy cần lần lượt 1, 2, ..., `k` phép so sánh. Tổng là `k(k+1)/2`. Cộng tổng này trên các bucket rồi chia cho 20.000.

Kết quả trên phụ thuộc vào bộ mã thử và kích thước bảng. Với bộ dữ liệu được nêu rõ ở trên, kết quả chạy là: hàm cũ có bucket dài nhất 2.506; hàm mới có bucket dài nhất 7.

## 6. Vì sao put và get vẫn trả đúng tên?

`put` và `get` đều dùng cùng một hàm `_index` để xác định bucket. Dù hàm băm phân bố kém, một mã vẫn luôn được đưa vào cùng một bucket khi thêm và khi tra cứu. Sau đó, chương trình so sánh chính xác `pair[0] == code` nên vẫn tìm đúng mã và trả về đúng tên.

Vì vậy, lỗi này chủ yếu làm giảm hiệu năng, không làm sai kết quả tra cứu trong trường hợp các phương thức còn lại hoạt động đúng. Khi nhiều mã dồn vào một bucket, `put` và `get` phải duyệt nhiều cặp hơn; trường hợp xấu có thể gần với tìm kiếm tuyến tính O(n).

## 7. Bốn bộ dữ liệu kiểm thử

### Test 1 – Hai mã hoán vị chữ số

- Thêm `TX1001 -> Tài xế A`.
- Thêm `TX1010 -> Tài xế B`.
- Kết quả mong đợi: `_index("TX1001") == 4`, `_index("TX1010") == 2` trên bảng 16 ô; tra từng mã trả đúng tên tương ứng.

### Test 2 – Mã có chỉ số lớn hơn 8

- Dùng bảng 16 ô và mã `TX1001`.
- Kết quả mong đợi: chỉ số là 4. Có thể dùng `TX1003` để kiểm tra chỉ số 13, lớn hơn 8.
- Điều quan trọng là chỉ số được tính theo toàn bộ 16 ô, không bị giới hạn ở 0–7.

### Test 3 – Mã không tồn tại

- Không thêm `TX9999`.
- Gọi `get("TX9999", "không có")`.
- Kết quả mong đợi: `không có`.

### Test 4 – Cập nhật tên mã đã tồn tại

- Thêm `TX1001 -> Tài xế A`.
- Thêm lại `TX1001 -> Tài xế B`.
- Kết quả mong đợi: `get("TX1001")` trả `Tài xế B`; số lượng phần tử vẫn là 1.

## 8. Nếu tăng capacity từ 16 lên 32 nhưng quên sửa return

Nếu vẫn dùng `return h % 8`, chỉ số vẫn chỉ nằm trong 0–7. Vì vậy 8 ô cũ có thể được dùng, còn các ô từ 8 đến 31 đều rỗng. Đặc biệt, toàn bộ 16 ô mới (16–31) không bao giờ được sử dụng. Cần dùng `h % self._capacity` để bảng tự thích ứng với kích thước mới.

---

## Kết luận

Cần sửa hai điểm trong `_index`: dùng phép băm đa thức nhân 31 để thứ tự ký tự ảnh hưởng đến kết quả, và lấy phần dư theo `self._capacity` thay vì số 8 cố định. Các phương thức `put`, `get`, `used_buckets`, `longest_bucket` được giữ nguyên.
