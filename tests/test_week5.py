"""Bộ test tuần 5 - Thuật toán cốt lõi & Bảng băm.

  - Bài viết hàm: kiem_tra_* nhận HÀM, tự gọi với nhiều đầu vào.
  - Bài viết class: kiem_tra_* nhận CLASS, tự tạo object và gọi phương thức theo từng kịch bản.
  - Bài đọc file (📡): đáp án tính từ chính file trong data/.
"""

from __future__ import annotations

try:
    from .runner import Case, kiem_tra, kiem_tra_gia_tri
except ImportError:  # khi chạy trực tiếp trong Colab, không qua package
    from runner import Case, kiem_tra, kiem_tra_gia_tri


def _tien_ich():
    try:
        from . import tien_ich_du_lieu
    except ImportError:  # khi chạy trực tiếp trong Colab, không qua package
        import tien_ich_du_lieu
    return tien_ich_du_lieu


def _duong_dan(ten_file):
    return str(_tien_ich().duong_dan_data(ten_file))


def _cham_kich_ban(ten_bai, doi_tuong, la_class, cac_kich_ban):
    """doi_tuong: hàm hoặc class của học viên. cac_kich_ban: list (mô tả, hàm nhận doi_tuong, mong đợi)."""
    hop_le = isinstance(doi_tuong, type) if la_class else (callable(doi_tuong) and not isinstance(doi_tuong, type))
    if not hop_le:
        return kiem_tra(ten_bai, None, [])
    cases = [Case(args=(kich_ban,), expected=mong_doi, mo_ta=mo_ta) for mo_ta, kich_ban, mong_doi in cac_kich_ban]
    return kiem_tra(ten_bai, lambda kich_ban: kich_ban(doi_tuong), cases)


def _tu_goi_lai(ham):
    """True nếu trong thân hàm có lời gọi tới chính tên hàm đó (đệ quy)."""
    return ham.__name__ in ham.__code__.co_names


def _doc_moc_lidar():
    """(list thời gian, list ô khoảng cách dạng chuỗi) của khoang_cach_truoc.csv."""
    thoi_gian, khoang_cach = [], []
    with open(_duong_dan("khoang_cach_truoc.csv"), encoding="utf-8") as f:
        next(f)
        for dong in f:
            t, kc = dong.strip().split(",")
            thoi_gian.append(float(t))
            khoang_cach.append(kc)
    return thoi_gian, khoang_cach


# --------------------------------------------------------------------------
# Bài 1: Đếm bước và Big O
# --------------------------------------------------------------------------

def kiem_tra_1_1(ham) -> bool:
    """tim_tuyen_tinh(ds, x) -> (chỉ số đầu tiên của x hoặc -1, số lần so sánh ds[i] == x)."""
    return kiem_tra(
        "Bài 1.1 - Tìm tuyến tính có đếm bước",
        ham,
        [
            Case(args=([100, 150, 200], 200), expected=(2, 3)),
            Case(args=([100, 150, 200], 100), expected=(0, 1), mo_ta="tim_tuyen_tinh([100, 150, 200], 100) - thấy ngay lần đầu"),
            Case(args=([100, 150, 200], 999), expected=(-1, 3), mo_ta="tim_tuyen_tinh([100, 150, 200], 999) - không có"),
            Case(args=([7, 7, 7], 7), expected=(0, 1), mo_ta="tim_tuyen_tinh([7, 7, 7], 7) - dừng ở lần thấy đầu tiên"),
            Case(args=([], 5), expected=(-1, 0), mo_ta="tim_tuyen_tinh([], 5) - list rỗng"),
        ],
    )


def kiem_tra_1_2(moc_thoi_gian, ket_qua_113, ket_qua_180) -> bool:
    """moc_thoi_gian: list float cột thoi_gian_s; ket_qua_113, ket_qua_180: tuple bài 1.1 tìm 113.1 và 180.0."""
    thoi_gian, _ = _doc_moc_lidar()
    co_list = isinstance(moc_thoi_gian, list)
    return kiem_tra_gia_tri("Bài 1.2 - Tìm mốc phanh gấp trong log LiDAR", [
        ("len(moc_thoi_gian)", len(moc_thoi_gian) if co_list else moc_thoi_gian, len(thoi_gian)),
        ("moc_thoi_gian[2262]", moc_thoi_gian[2262] if co_list and len(moc_thoi_gian) > 2262 else None, thoi_gian[2262]),
        ("ket_qua_113 (tìm 113.1)", ket_qua_113, (thoi_gian.index(113.1), thoi_gian.index(113.1) + 1)),
        ("ket_qua_180 (tìm 180.0, mốc cuối)", ket_qua_180, (thoi_gian.index(180.0), thoi_gian.index(180.0) + 1)),
    ])


# --------------------------------------------------------------------------
# Bài 2: Đệ quy
# --------------------------------------------------------------------------

def kiem_tra_2_1(ham) -> bool:
    """dem_canh_bao(ds, nguong) -> số phần tử <= nguong, viết bằng đệ quy."""
    return _cham_kich_ban("Bài 2.1 - Đếm cảnh báo bằng đệ quy", ham, False, [
        ("dem_canh_bao([12.0, 4.5, 3.0, 8.0], 5.0)", lambda f: f([12.0, 4.5, 3.0, 8.0], 5.0), 2),
        ("dem_canh_bao([], 5.0) - list rỗng", lambda f: f([], 5.0), 0),
        ("dem_canh_bao([5.0], 5.0) - bằng ngưỡng vẫn đếm", lambda f: f([5.0], 5.0), 1),
        ("dem_canh_bao([6.0], 5.0)", lambda f: f([6.0], 5.0), 0),
        ("dem_canh_bao([1.0, 2.0, 3.0], 2.5)", lambda f: f([1.0, 2.0, 3.0], 2.5), 2),
        ("hàm có gọi lại chính nó (đệ quy)", _tu_goi_lai, True),
    ])


def kiem_tra_2_2(ham) -> bool:
    """thap_ha_noi(so_dia, cot_nguon="A", cot_dich="C", cot_trung_gian="B") -> list[tuple] (giữ nguyên khoá cũ)."""
    return kiem_tra(
        "Bài 2.2 - Tháp Hà Nội",
        ham,
        [
            Case(args=(1,), expected=[("A", "C")], mo_ta="1 đĩa"),
            Case(args=(2,), expected=[("A", "B"), ("A", "C"), ("B", "C")], mo_ta="2 đĩa"),
            Case(
                args=(3,),
                expected=[("A", "C"), ("A", "B"), ("C", "B"), ("A", "C"), ("B", "A"), ("B", "C"), ("A", "C")],
                mo_ta="3 đĩa - đúng 7 bước (2^3 - 1)",
            ),
        ],
    )


# --------------------------------------------------------------------------
# Bài 3: Sắp xếp
# --------------------------------------------------------------------------

def _xep_giu_goc(f):
    goc = [{"ten": "coc", "khoang_cach": 5.2}, {"ten": "xe", "khoang_cach": 1.1}, {"ten": "nguoi", "khoang_cach": 3.0}]
    f(goc)
    return [vc["ten"] for vc in goc]


def kiem_tra_3_1(ham) -> bool:
    """sap_xep_vat_can(danh_sach) -> list mới, tăng dần theo "khoang_cach" (Merge Sort, không dùng sorted/sort)."""
    a, b, c = {"ten": "a", "khoang_cach": 5.0}, {"ten": "b", "khoang_cach": 1.0}, {"ten": "c", "khoang_cach": 3.0}
    xe, coc, nguoi = {"ten": "xe", "khoang_cach": 2.0}, {"ten": "coc", "khoang_cach": 2.0}, {"ten": "nguoi", "khoang_cach": 0.5}
    return _cham_kich_ban("Bài 3.1 - Sắp xếp mảng vật cản (Merge Sort)", ham, False, [
        ("3 vật cản a 5.0, b 1.0, c 3.0", lambda f: f([a, b, c]), [b, c, a]),
        ("danh sách rỗng", lambda f: f([]), []),
        ("1 phần tử", lambda f: f([{"ten": "solo", "khoang_cach": 2.0}]), [{"ten": "solo", "khoang_cach": 2.0}]),
        ("xe 2.0, coc 2.0, nguoi 0.5 - bằng nhau giữ thứ tự cũ", lambda f: f([xe, coc, nguoi]), [nguoi, xe, coc]),
        ("list gốc không đổi thứ tự (tên theo thứ tự cũ)", _xep_giu_goc, ["coc", "xe", "nguoi"]),
        ("không dùng sorted hay .sort()", lambda f: not ({"sorted", "sort"} & set(f.__code__.co_names)), True),
    ])


def _dap_an_3_2():
    mau = []
    with open(_duong_dan("imu.csv"), encoding="utf-8") as f:
        next(f)
        for dong in f:
            o = dong.strip().split(",")
            mau.append((float(o[0]), float(o[1])))
    return sorted(mau, key=lambda m: m[1])[:5]


def kiem_tra_3_2(phanh_manh_nhat) -> bool:
    """phanh_manh_nhat -> list 5 tuple (thoi_gian_s, ax) có ax nhỏ nhất (âm nhất) trong imu.csv, ax nhỏ nhất trước."""
    dap_an = _dap_an_3_2()
    co_list = isinstance(phanh_manh_nhat, list)
    cap = [("len(phanh_manh_nhat)", len(phanh_manh_nhat) if co_list else phanh_manh_nhat, 5)]
    for i, mau in enumerate(dap_an):
        thuc_te = phanh_manh_nhat[i] if co_list and len(phanh_manh_nhat) > i else None
        cap.append((f"phanh_manh_nhat[{i}]", thuc_te, mau))
    return kiem_tra_gia_tri("Bài 3.2 - Năm lần phanh mạnh nhất", cap)


# --------------------------------------------------------------------------
# Bài 4: Tìm kiếm nhị phân
# --------------------------------------------------------------------------

class _SoDem:
    """Số nguyên đếm mỗi lần bị so sánh, để biết hàm tìm kiếm so sánh bao nhiêu lần."""

    dem = 0

    def __init__(self, gia_tri):
        self.gia_tri = gia_tri

    def _so(self, khac):
        _SoDem.dem += 1
        return khac.gia_tri if isinstance(khac, _SoDem) else khac

    def __eq__(self, khac):
        return self.gia_tri == self._so(khac)

    def __ne__(self, khac):
        return self.gia_tri != self._so(khac)

    def __lt__(self, khac):
        return self.gia_tri < self._so(khac)

    def __le__(self, khac):
        return self.gia_tri <= self._so(khac)

    def __gt__(self, khac):
        return self.gia_tri > self._so(khac)

    def __ge__(self, khac):
        return self.gia_tri >= self._so(khac)

    __hash__ = None


def _tim_trong_1000_moc(f):
    ds = [_SoDem(100 + 5 * i) for i in range(1000)]
    _SoDem.dem = 0
    chi_so = f(ds, 100 + 5 * 742)
    return (chi_so, _SoDem.dem <= 40)


def kiem_tra_4_1(ham) -> bool:
    """tim_nhi_phan(ds, x) -> chỉ số của x trong ds đã sắp tăng dần, hoặc -1 (giữ các kịch bản binary_search_log khoá cũ)."""
    moc = [100, 150, 200, 250, 300, 350, 400]
    return _cham_kich_ban("Bài 4.1 - Tìm kiếm nhị phân", ham, False, [
        ("tim_nhi_phan([100, ..., 400], 250)", lambda f: f(moc, 250), 3),
        ("tim_nhi_phan([100, ..., 400], 999) - không tồn tại", lambda f: f(moc, 999), -1),
        ("tim_nhi_phan([100], 100) - mảng 1 phần tử", lambda f: f([100], 100), 0),
        ("tim_nhi_phan([100, ..., 400], 100) - phần tử đầu", lambda f: f(moc, 100), 0),
        ("tim_nhi_phan([100, ..., 400], 400) - phần tử cuối", lambda f: f(moc, 400), 6),
        ("tim_nhi_phan([], 5) - list rỗng", lambda f: f([], 5), -1),
        ("1000 mốc: (chỉ số, so sánh không quá 40 lần)", _tim_trong_1000_moc, (742, True)),
    ])


def _dap_an_4_2():
    thoi_gian, khoang_cach = _doc_moc_lidar()
    moc_loi = []
    with open(_duong_dan("ma_loi.csv"), encoding="utf-8") as f:
        next(f)
        for dong in f:
            t, ma = dong.strip().split(",")
            if ma == "C0035":
                moc_loi.append(float(t))
    return moc_loi, [float(khoang_cach[thoi_gian.index(t)]) / 100 for t in moc_loi]


def kiem_tra_4_2(kc_luc_bao_loi) -> bool:
    """kc_luc_bao_loi -> list khoảng cách (m) LiDAR tại các mốc ECU báo mã C0035, theo thứ tự thời gian."""
    moc_loi, dap_an = _dap_an_4_2()
    co_list = isinstance(kc_luc_bao_loi, list)
    cap = [("len(kc_luc_bao_loi)", len(kc_luc_bao_loi) if co_list else kc_luc_bao_loi, len(dap_an))]
    for i, (t, kc) in enumerate(zip(moc_loi, dap_an)):
        thuc_te = kc_luc_bao_loi[i] if co_list and len(kc_luc_bao_loi) > i else None
        cap.append((f"kc_luc_bao_loi[{i}] (giây {t:.2f})", thuc_te, kc))
    return kiem_tra_gia_tri("Bài 4.2 - Khoảng cách lúc ECU báo lỗi", cap)


# --------------------------------------------------------------------------
# Dự án tuần 5 - Bảng băm tự cài đặt
# --------------------------------------------------------------------------

def _chay_kich_ban_bb(TenLop, so_kich_ban):
    if so_kich_ban == 1:
        bb = TenLop()
        bb.insert("a", 1)
        return bb.get("a")
    if so_kich_ban == 2:
        bb = TenLop()
        return bb.get("khong_ton_tai")
    if so_kich_ban == 3:
        bb = TenLop()
        bb.insert("x", 1)
        bb.insert("x", 2)  # insert lại cùng khoá -> phải ghi đè, không nhân đôi
        return bb.get("x")
    if so_kich_ban == 4:
        bb = TenLop()
        bb.insert("y", 5)
        da_xoa = bb.delete("y")
        return (da_xoa, bb.get("y"))
    if so_kich_ban == 5:
        bb = TenLop()
        return bb.delete("khong_ton_tai")
    if so_kich_ban == 6:
        # kich_thuoc=1 -> ép mọi khoá vào CÙNG một ngăn để kiểm tra xử lý xung đột
        bb = TenLop(kich_thuoc=1)
        bb.insert("a", 1)
        bb.insert("b", 2)
        return (bb.get("a"), bb.get("b"))
    if so_kich_ban == 7:
        bb = TenLop(kich_thuoc=8)
        return (type(bb.bang).__name__, len(bb.bang))
    raise ValueError(f"kịch bản không hợp lệ: {so_kich_ban}")


def kiem_tra_du_an(TenLop) -> bool:
    """class BangBam tự cài đặt bằng list (KHÔNG dùng dict/set có sẵn của Python).

    __init__(self, kich_thuoc=16) -> self.bang là list gồm kich_thuoc ngăn rỗng
    insert(self, khoa, gia_tri) -> nếu khoa đã tồn tại thì GHI ĐÈ giá trị, không thêm trùng
    get(self, khoa) -> giá trị, hoặc None nếu không tồn tại
    delete(self, khoa) -> True nếu xoá được, False nếu khoá không tồn tại
    """
    ham = (lambda so: _chay_kich_ban_bb(TenLop, so)) if isinstance(TenLop, type) else None
    return kiem_tra(
        "Dự án tuần 5 (phần 1) - Bảng băm tự cài đặt",
        ham,
        [
            Case(args=(1,), expected=1, mo_ta="insert rồi get"),
            Case(args=(2,), expected=None, mo_ta="get khoá không tồn tại"),
            Case(args=(3,), expected=2, mo_ta="insert 2 lần cùng khoá -> ghi đè"),
            Case(args=(4,), expected=(True, None), mo_ta="xoá rồi get lại phải ra None"),
            Case(args=(5,), expected=False, mo_ta="xoá khoá không tồn tại"),
            Case(args=(6,), expected=(1, 2), mo_ta="2 khoá cùng ngăn (xung đột) vẫn phải lấy đúng giá trị từng khoá"),
            Case(args=(7,), expected=("list", 8), mo_ta="BangBam(kich_thuoc=8).bang là list gồm 8 ngăn"),
        ],
    )


def _dap_an_du_an_2():
    dem = {}
    with open(_duong_dan("ma_loi.csv"), encoding="utf-8") as f:
        next(f)
        for dong in f:
            ma = dong.strip().split(",")[1]
            dem[ma] = dem.get(ma, 0) + 1
    return dem


def kiem_tra_du_an_2(dem_ma_loi) -> bool:
    """dem_ma_loi -> object BangBam: khoá là mã lỗi trong ma_loi.csv, giá trị là số lần báo."""
    ten_bai = "Dự án tuần 5 (phần 2) - Đếm mã lỗi bằng bảng băm của bạn"
    if dem_ma_loi is None:
        return kiem_tra_gia_tri(ten_bai, [("dem_ma_loi", None, "một object BangBam")])

    def lay(ma):
        try:
            return dem_ma_loi.get(ma)
        except Exception as loi:  # noqa: BLE001 - class của học viên có thể lỗi
            return f"lỗi {type(loi).__name__}: {loi}"

    cap = [("type(dem_ma_loi).__name__", type(dem_ma_loi).__name__, "BangBam")]
    cap += [(f'dem_ma_loi.get("{ma}")', lay(ma), so) for ma, so in _dap_an_du_an_2().items()]
    cap.append(('dem_ma_loi.get("P9999") is None', lay("P9999") is None, True))
    return kiem_tra_gia_tri(ten_bai, cap)
