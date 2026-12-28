
# Phản biện mã AI: Sắp xếp đánh giá sản phẩm

## 1. Bộ dữ liệu thử

| STT | Dữ liệu đầu vào | Kết quả đúng | Lỗi phát hiện |
|---|---|---|---|
| 1 | `[("DG01",3),("DG02",5)]` | DG02-5, DG01-3 | Lỗi 1: Không chèn được lên đầu |
| 2 | `[("DG01",5),("DG02",4),("DG03",4)]` | DG01-5, DG02-4, DG03-4 | Lỗi 2: Đảo thứ tự cùng sao |
| 3 | `[("DG01",5),("DG02",3),("DG03",4)]` | DG01-5, DG03-4, DG02-3 | Lỗi 3: Thay đổi list gốc |
| 4 | `[("DG01",3),("DG02",2),("DG03",5),("DG04",1)]` | DG03-5, DG01-3, DG02-2, DG04-1 | Lỗi 1 |
| 5 | `[("DG01",2),("DG02",1),("DG03",5)]` | DG03-5, DG01-2, DG02-1 | Lỗi 1 |
| 6 | `[("DG01",3),("DG02",3),("DG03",3)]` | Giữ nguyên thứ tự | Lỗi 2 |

## 2. Phân tích lỗi

**Lỗi 1 – Điều kiện `j > 0`:**
- Không kiểm tra được phần tử ở vị trí 0.
- Đánh giá có số sao cao hơn không thể chèn lên đầu.
- Sửa thành `j >= 0`.

**Lỗi 2 – Điều kiện `result[j][1] <= current[1]`:**
- Khi hai đánh giá bằng sao, phần tử cũ vẫn bị dịch sang phải.
- Đánh giá gửi sau có thể đứng trước đánh giá gửi trước.
- Sửa thành `<` để giữ tính ổn định.

**Lỗi 3 – `result = reviews`:**
- Hai biến cùng tham chiếu đến một list.
- Sắp xếp `result` cũng làm thay đổi list gốc.
- Sửa thành `result = reviews.copy()`.

**Mã Insertion Sort sau khi sửa:**

    def sort_reviews(reviews):
        """Sắp xếp sao giảm dần, giữ thứ tự gửi nếu cùng sao."""
        result = reviews.copy()
        for i in range(1, len(result)):
            current = result[i]
            j = i - 1
            while j >= 0 and result[j][1] < current[1]:
                result[j + 1] = result[j]
                j -= 1
            result[j + 1] = current
        return result

## 3. Đánh giá lời giải thích của AI

| Giải thích | Đánh giá |
|---|---|
| Insertion Sort phù hợp dữ liệu gần xếp xong | Đúng, nhưng mã vẫn đang chứa lỗi |
| `result[j][1] <= current[1]` giúp giữ thứ tự cùng sao | Sai, phải dùng `<` |
| `result = reviews` tạo list mới | Sai, phải dùng `copy()` |
| Ba test ban đầu đã đủ | Sai, thiếu các trường hợp biên |

**Vì sao 3 test ban đầu vẫn đạt?**
- Danh sách đã xếp: không cần dịch phần tử.
- Chèn vào giữa: không cần chèn lên đầu và không có sao trùng.
- Một phần tử: vòng lặp không chạy.

Các test cũng chưa kiểm tra list gốc có bị thay đổi hay không.

## 4. Nhật ký giữ – sửa – loại bỏ

| Thành phần | Xử lý | Lý do |
|---|---|---|
| Tên hàm, docstring | Giữ | Đúng yêu cầu |
| Vòng `for` | Giữ | Đúng cấu trúc Insertion Sort |
| `result = reviews` | Sửa | Dùng `reviews.copy()` |
| `j > 0` | Sửa | Dùng `j >= 0` |
| `result[j][1] <= current[1]` | Sửa | Dùng `<` |
| Lệnh dịch và chèn | Giữ | Đúng ý tưởng thuật toán |

## 5. Giải pháp thứ hai: Counting Sort

Vì số sao chỉ có 5 mức từ 1 đến 5, có thể gom đánh giá vào 5 nhóm rồi nối nhóm từ 5 sao xuống 1 sao.

**Mã minh họa:**

    def sort_reviews_v2(reviews):
        """Sắp xếp đánh giá bằng cách gom nhóm theo 5 mức sao."""
        buckets = [[], [], [], [], []]  # Tạo 5 nhóm, lần lượt cho 1 đến 5 sao

        for review in reviews:  # Duyệt đánh giá theo thứ tự gửi ban đầu
            buckets[review[1] - 1].append(review)  # Thêm vào nhóm tương ứng với số sao

        result = []  # Tạo list kết quả mới
        for star in range(4, -1, -1):  # Duyệt nhóm từ 5 sao về 1 sao
            result.extend(buckets[star])  # Nối các đánh giá trong nhóm vào kết quả

        return result  # Trả về list mới

Cách này giữ thứ tự gửi của các đánh giá cùng sao và không làm thay đổi list gốc.

## 6. So sánh hai giải pháp

| Tiêu chí | Insertion Sort | Counting Sort |
|---|---|---|
| Thời gian | Tốt nhất O(n), xấu nhất O(n²) | O(n + k), k = 5 nên là O(n) |
| Bộ nhớ phụ | O(n) do tạo bản sao | O(n + k) |
| Ưu điểm | Dễ hiểu, hợp dữ liệu gần xếp xong | Nhanh khi số mức sao cố định |
| Hạn chế | Chậm với danh sách lớn | Phụ thuộc số sao từ 1 đến 5 |
| Đo 10.000 đánh giá | 2548,606 ms | 0,471 ms |

*Đo bằng timeit.repeat, lấy trung vị của 7 lần chạy; kết quả có thể khác tùy máy.*

**Lựa chọn:** Chọn Counting Sort vì bài toán chỉ có 5 mức sao từ 1 đến 5. Thay vì phải so sánh từng đánh giá để tìm vị trí phù hợp, thuật toán chỉ cần chia đánh giá vào 5 nhóm rồi ghép các nhóm lại theo thứ tự từ 5 sao xuống 1 sao. Cách này giúp tiết kiệm thời gian khi số lượng đánh giá lớn, đồng thời vẫn giữ nguyên thứ tự gửi của những đánh giá có cùng số sao.