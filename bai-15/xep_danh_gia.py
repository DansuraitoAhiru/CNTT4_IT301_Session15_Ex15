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


if __name__ == "__main__":
    reviews = [("DG01", 5), ("DG02", 3), ("DG03", 4), ("DG04", 2)]
    print(sort_reviews(reviews))