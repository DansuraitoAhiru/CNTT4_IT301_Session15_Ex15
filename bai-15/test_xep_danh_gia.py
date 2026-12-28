from xep_danh_gia import sort_reviews

# 6 test lỗi của mình với hàm sort_reviews ban đầu
def test_chen_len_dau():
    reviews = [("DG01", 3), ("DG02", 5)]
    original = reviews.copy()

    assert sort_reviews(reviews) == [("DG02", 5), ("DG01", 3)]
    assert reviews == original


def test_giu_thu_tu_cung_so_sao():
    reviews = [("DG01", 5), ("DG02", 4), ("DG03", 4)]

    assert sort_reviews(reviews) == [
        ("DG01", 5), ("DG02", 4), ("DG03", 4)
    ]


def test_khong_thay_doi_list_goc():
    reviews = [("DG01", 5), ("DG02", 3), ("DG03", 4)]
    original = reviews.copy()

    result = sort_reviews(reviews)

    assert result == [("DG01", 5), ("DG03", 4), ("DG02", 3)]
    assert reviews == original
    assert result is not reviews


def test_nhieu_muc_sao():
    reviews = [
        ("DG01", 3), ("DG02", 2),
        ("DG03", 5), ("DG04", 1)
    ]

    assert sort_reviews(reviews) == [
        ("DG03", 5), ("DG01", 3),
        ("DG02", 2), ("DG04", 1)
    ]


def test_phan_tu_sao_cao_o_cuoi():
    reviews = [("DG01", 2), ("DG02", 1), ("DG03", 5)]

    assert sort_reviews(reviews) == [
        ("DG03", 5), ("DG01", 2), ("DG02", 1)
    ]


def test_tat_ca_cung_so_sao():
    reviews = [("DG01", 3), ("DG02", 3), ("DG03", 3)]

    assert sort_reviews(reviews) == [
        ("DG01", 3), ("DG02", 3), ("DG03", 3)
    ]


# test có sẵn của đề
def test_da_xep_san():
    data = [("DG1", 5), ("DG2", 4), ("DG3", 3)]
    assert sort_reviews(data) == [("DG1", 5), ("DG2", 4), ("DG3", 3)]


def test_chen_vao_giua():
    data = [("DG1", 5), ("DG2", 3), ("DG3", 4)]
    assert sort_reviews(data) == [("DG1", 5), ("DG3", 4), ("DG2", 3)]


def test_mot_danh_gia():
    assert sort_reviews([("DG1", 2)]) == [("DG1", 2)]