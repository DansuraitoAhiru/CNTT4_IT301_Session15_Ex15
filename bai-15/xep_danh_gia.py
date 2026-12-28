"""Xếp đánh giá sản phẩm để hiển thị trên trang chi tiết Lazada (mã do trợ lý AI viết)."""

# hàm gốc
# def sort_reviews(reviews):
#     """Trả về list đánh giá mới, số sao giảm dần; cùng số sao thì đánh giá gửi trước đứng trước."""
#     result = reviews
#     for i in range(1, len(result)):
#         current = result[i]
#         j = i - 1
#         while j > 0 and result[j][1] <= current[1]:
#             result[j + 1] = result[j]
#             j -= 1
#         result[j + 1] = current
#     return result


# hàm đã sửa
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


def sort_reviews_v2(reviews):
    """Sắp xếp đánh giá bằng cách gom nhóm theo 5 mức sao."""
    buckets = [[], [], [], [], []]  # Tạo 5 nhóm, lần lượt cho 1 đến 5 sao

    for review in reviews:  # Duyệt đánh giá theo thứ tự gửi ban đầu
        buckets[review[1] - 1].append(review)  # Thêm vào nhóm tương ứng với số sao

    result = []  # Tạo list kết quả mới
    for star in range(4, -1, -1):  # Duyệt nhóm từ 5 sao về 1 sao
        result.extend(buckets[star])  # Nối các đánh giá trong nhóm vào kết quả

    return result  # Trả về list mới

reviews_1 = [("DG01", 3), ("DG02", 5)]
original_1 = reviews_1.copy()
result_1 = sort_reviews(reviews_1)
if result_1 == [("DG02", 5), ("DG01", 3)] and reviews_1 == original_1:
    print("ĐẠT - Chèn phần tử lên đầu")
else:
    print("LỖI - Chèn phần tử lên đầu")


reviews_2 = [("DG01", 5), ("DG02", 4), ("DG03", 4)]
result_2 = sort_reviews(reviews_2)
if result_2 == [("DG01", 5), ("DG02", 4), ("DG03", 4)]:
    print("ĐẠT - Giữ thứ tự cùng số sao")
else:
    print("LỖI - Giữ thứ tự cùng số sao")


reviews_3 = [("DG01", 5), ("DG02", 3), ("DG03", 4)]
original_3 = reviews_3.copy()
result_3 = sort_reviews(reviews_3)
if (result_3 == [("DG01", 5), ("DG03", 4), ("DG02", 3)]
        and reviews_3 == original_3
        and result_3 is not reviews_3):
    print("ĐẠT - Không thay đổi list gốc")
else:
    print("LỖI - Không thay đổi list gốc")


reviews_4 = [("DG01", 3), ("DG02", 2), ("DG03", 5), ("DG04", 1)]
result_4 = sort_reviews(reviews_4)
if result_4 == [("DG03", 5), ("DG01", 3), ("DG02", 2), ("DG04", 1)]:
    print("ĐẠT - Nhiều mức sao")
else:
    print("LỖI - Nhiều mức sao")


reviews_5 = [("DG01", 2), ("DG02", 1), ("DG03", 5)]
result_5 = sort_reviews(reviews_5)
if result_5 == [("DG03", 5), ("DG01", 2), ("DG02", 1)]:
    print("ĐẠT - Phần tử sao cao ở cuối")
else:
    print("LỖI - Phần tử sao cao ở cuối")


reviews_6 = [("DG01", 3), ("DG02", 3), ("DG03", 3)]
result_6 = sort_reviews(reviews_6)
if result_6 == [("DG01", 3), ("DG02", 3), ("DG03", 3)]:
    print("ĐẠT - Tất cả cùng số sao")
else:
    print("LỖI - Tất cả cùng số sao")


if __name__ == "__main__":
    reviews = [("DG01", 5), ("DG02", 3), ("DG03", 4), ("DG04", 2)]
    print(sort_reviews(reviews))