"""Bộ test tuần 5 - Thuật toán cốt lõi & Bảng băm.

  - Bài viết hoặc sửa hàm: kiem_tra_* nhận HÀM, tự gọi với nhiều đầu vào.
  - Bài viết hoặc sửa class: kiem_tra_* nhận CLASS, tự tạo object và gọi phương thức theo từng kịch bản.
  - Bài đoán kết quả, điền vết chạy: kiem_tra_* nhận dict hoặc list học viên gán, so với kết quả chạy thật.
  - Bài đọc file (📡): đáp án tính từ chính file trong data/.
"""

from __future__ import annotations

try:
    from . import runner as _runner
    from .runner import Case, kiem_tra, kiem_tra_gia_tri
except ImportError:  # khi chạy trực tiếp trong Colab, không qua package
    import runner as _runner
    from runner import Case, kiem_tra, kiem_tra_gia_tri

XANH, DO, VANG, XAM, RESET = _runner.XANH, _runner.DO, _runner.VANG, _runner.XAM, _runner.RESET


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


def _chuan_hoa(gia_tri):
    """Bỏ khác biệt cách gõ: "O(n²)", "O(n^2)", "o(n ** 2)" coi như nhau."""
    if not isinstance(gia_tri, str):
        return gia_tri
    return gia_tri.replace(" ", "").replace("²", "^2").replace("**", "^").lower()


def _cham_an_dap_an(ten_bai, cap, giai_thich=""):
    """Chấm bài đọc code: báo đúng/sai từng mục, KHÔNG in đáp án. Sai thì in gợi ý, đạt hết thì in giải thích.

    cap: list (nhãn, giá trị học viên, giá trị đúng, gợi ý).
    """
    print(f"\n{ten_bai}")
    dat = 0
    for i, (nhan, thuc_te, dung, goi_y) in enumerate(cap, 1):
        chua_lam = thuc_te is None or thuc_te == "chua chon"
        if not chua_lam and _runner._giong_nhau(_chuan_hoa(thuc_te), _chuan_hoa(dung)):
            dat += 1
            print(f"  {XANH}PASS  câu {i}{RESET}: {nhan} -> {_runner._rut_gon(thuc_te)}")
            continue
        print(f"  {DO}FAIL  câu {i}{RESET}: {nhan}")
        if chua_lam:
            print(f"     {XAM}bạn ghi :{RESET} chưa điền")
        else:
            print(f"     {XAM}bạn ghi :{RESET} {_runner._rut_gon(thuc_te)} - chưa đúng")
            print(f"     {XAM}gợi ý   :{RESET} {goi_y}")
    tong = len(cap)
    if dat == tong:
        print(f"  {XANH}Kết quả: {dat}/{tong} — Đạt!{RESET}")
        if giai_thich:
            print(f"  {XAM}Vì sao: {giai_thich}{RESET}")
    else:
        print(f"  {VANG}Kết quả: {dat}/{tong} — Đọc lại code ở các câu còn đỏ rồi sửa đáp án.{RESET}")
    if _runner.STRICT and dat < tong:
        raise AssertionError(f"{ten_bai}: {dat}/{tong} câu đúng")
    return dat == tong


def _cham_du_doan(ten_bai, du_doan, dap_an, giai_thich=""):
    """Bài đoán kết quả. du_doan: dict của học viên. dap_an: dict khoá -> (nhãn, giá trị đúng, gợi ý)."""
    if not isinstance(du_doan, dict):
        du_doan = {}
    cap = [(f'"{khoa}": {nhan}', du_doan.get(khoa), dung, goi_y) for khoa, (nhan, dung, goi_y) in dap_an.items()]
    return _cham_an_dap_an(ten_bai, cap, giai_thich)


def _vi_sao(dat, giai_thich):
    """In lời giải thích sau khi một bài sửa lỗi đã đạt."""
    if dat:
        print(f"  {XAM}Vì sao: {giai_thich}{RESET}")
    return dat


def thu(ham, *tham_so):
    """Gọi thử ham(*tham_so), in lời gọi và kết quả. Hàm báo lỗi thì in tên lỗi, không dừng ô."""
    loi_goi = f"{getattr(ham, '__name__', 'ham')}({', '.join(repr(t) for t in tham_so)})"
    try:
        print(f"{loi_goi} -> {ham(*tham_so)!r}")
    except Exception as loi:  # noqa: BLE001 - mục đích là cho học viên thấy lỗi
        print(f"{loi_goi} -> lỗi {type(loi).__name__}: {loi}")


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

def kiem_tra_1_1(big_o) -> bool:
    """big_o -> dict "a".."e" -> Big O của 5 hàm trong đề."""
    return _cham_du_doan("Bài 1.1 - Đọc code, đoán Big O", big_o, {
        "a": ("tong(ds)", "O(n)", "hàm có mấy vòng lặp, mỗi vòng đi qua bao nhiêu phần tử?"),
        "b": ("phan_tu_cuoi(ds)", "O(1)", "hàm có vòng lặp nào không? ds[-1] lấy thẳng một vị trí"),
        "c": ("co_cap_gan_nhau(ds)", "O(n^2)", "đếm số vòng for lồng nhau; xấu nhất là không có cặp nào trùng"),
        "d": ("so_lan_chia_doi(n)", "O(log n)", "mỗi vòng n còn một nửa. Từ 1000 xuống 1 mất mấy vòng?"),
        "e": ("co_ma_lap_lai(cac_ma)", "O(n^2)", "`x in ds` với ds là list tự nó duyệt cả list, và nó nằm trong vòng for"),
    }, "hàm e chỉ có một chữ for, nhưng `in` trên list là một vòng lặp ẩn, nên vẫn là hai vòng lồng nhau.")


def kiem_tra_1_2(ham) -> bool:
    """tim_tuyen_tinh(ds, x) -> (chỉ số đầu tiên của x hoặc -1, số lần so sánh ds[i] == x)."""
    return kiem_tra(
        "Bài 1.2 - Tìm tuyến tính có đếm bước",
        ham,
        [
            Case(args=([100, 150, 200], 200), expected=(2, 3)),
            Case(args=([100, 150, 200], 100), expected=(0, 1), mo_ta="tim_tuyen_tinh([100, 150, 200], 100) - thấy ngay lần đầu"),
            Case(args=([100, 150, 200], 999), expected=(-1, 3), mo_ta="tim_tuyen_tinh([100, 150, 200], 999) - không có"),
            Case(args=([7, 7, 7], 7), expected=(0, 1), mo_ta="tim_tuyen_tinh([7, 7, 7], 7) - dừng ở lần thấy đầu tiên"),
            Case(args=([], 5), expected=(-1, 0), mo_ta="tim_tuyen_tinh([], 5) - list rỗng"),
        ],
    )


class _MaDem:
    """Phần tử đếm số lần bị so sánh bằng ==, băm được như số nguyên."""

    dem = 0

    def __init__(self, gia_tri):
        self.gia_tri = gia_tri

    def __eq__(self, khac):
        _MaDem.dem += 1
        return isinstance(khac, _MaDem) and self.gia_tri == khac.gia_tri

    def __hash__(self):
        return hash(self.gia_tri)


def _loai_trung_300(f):
    ds = [_MaDem(i) for i in range(300)] + [_MaDem(5), _MaDem(17)]
    _MaDem.dem = 0
    ket_qua = f(ds)
    return (len(ket_qua), _MaDem.dem <= 600)


def kiem_tra_1_3(ham) -> bool:
    """loai_trung(ds) -> list mới bỏ phần tử lặp, giữ thứ tự lần gặp đầu, chạy O(n)."""
    return _vi_sao(_cham_kich_ban("Bài 1.3 - Sửa hàm bỏ trùng cho nhanh", ham, False, [
        ('loai_trung(["P0113", "P0113", "C0035"])', lambda f: f(["P0113", "P0113", "C0035"]), ["P0113", "C0035"]),
        ('loai_trung(["C0035", "P0113", "C0035", "U0121", "P0113"]) - giữ thứ tự gặp đầu',
         lambda f: f(["C0035", "P0113", "C0035", "U0121", "P0113"]), ["C0035", "P0113", "U0121"]),
        ("loai_trung([]) - list rỗng", lambda f: f([]), []),
        ("loai_trung([4, 4, 4])", lambda f: f([4, 4, 4]), [4]),
        ("302 phần tử, 300 giá trị khác nhau: (độ dài, so sánh == không quá 600 lần)", _loai_trung_300, (300, True)),
    ]), "`x not in ket_qua` duyệt cả list ket_qua ở mỗi vòng for. Hỏi `in` trên set thì không phải duyệt.")


# --------------------------------------------------------------------------
# Bài 2: Đệ quy
# --------------------------------------------------------------------------

def kiem_tra_2_1(cac_loi_goi, cac_gia_tri_tra_ve) -> bool:
    """Vết chạy dao_chuoi("P01"): tham số các lời gọi theo thứ tự gọi, các giá trị theo thứ tự trả về."""
    return _cham_an_dap_an("Bài 2.1 - Vết chạy dao_chuoi", [
        ("cac_loi_goi (tham số s, theo thứ tự gọi)", cac_loi_goi, ["P01", "01", "1", ""],
         'lời gọi đầu là "P01"; mỗi lần gọi tiếp, tham số là s[1:], mất ký tự đầu, tới chuỗi rỗng thì dừng'),
        ("cac_gia_tri_tra_ve (theo thứ tự trả về)", cac_gia_tri_tra_ve, ["", "1", "10", "10P"],
         "lần gọi với chuỗi rỗng trả về trước tiên; mỗi lớp phía trên lấy kết quả đó nối thêm s[0] của mình vào cuối"),
    ], "lời gọi sâu nhất trả về trước, nên ký tự cuối của chuỗi được nối vào trước, ký tự đầu nối vào sau cùng.")


def _thap_ha_noi(so_dia, cot_nguon="A", cot_dich="C", cot_trung_gian="B"):
    if so_dia == 0:
        return []
    return (_thap_ha_noi(so_dia - 1, cot_nguon, cot_trung_gian, cot_dich)
            + [(cot_nguon, cot_dich)]
            + _thap_ha_noi(so_dia - 1, cot_trung_gian, cot_dich, cot_nguon))


def kiem_tra_2_2(du_doan_2_2) -> bool:
    """du_doan_2_2 -> dict "a", "b", "c": kết quả của thap_ha_noi cho sẵn trong đề."""
    return _cham_du_doan("Bài 2.2 - Đọc Tháp Hà Nội", du_doan_2_2, {
        "a": ("thap_ha_noi(2)", _thap_ha_noi(2),
              'thap_ha_noi(2) = thap_ha_noi(1, "A", "B", "C") + [("A", "C")] + thap_ha_noi(1, "B", "C", "A"); '
              "mỗi lời gọi 1 đĩa cho đúng một bước (nguồn, đích) của nó"),
        "b": ("thap_ha_noi(3)[3]", _thap_ha_noi(3)[3],
              "với 3 đĩa, phần (1) dời 2 đĩa nên có 3 bước, chỉ số 0 đến 2. Vậy chỉ số 3 thuộc phần nào?"),
        "c": ("len(thap_ha_noi(10))", len(_thap_ha_noi(10)),
              "số bước với 1, 2, 3 đĩa là 1, 3, 7: thêm một đĩa thì gấp đôi rồi cộng 1"),
    }, "số bước của n đĩa là 2 lần số bước của n - 1 đĩa, cộng 1 bước cho đĩa lớn nhất, tức 2^n - 1.")


def kiem_tra_2_3(ham) -> bool:
    """dem_canh_bao(ds, nguong) đã sửa -> số phần tử <= nguong, vẫn đệ quy."""
    return _vi_sao(_cham_kich_ban("Bài 2.3 - Sửa hàm đếm cảnh báo", ham, False, [
        ("dem_canh_bao([12.0, 4.5, 3.0, 8.0], 5.0)", lambda f: f([12.0, 4.5, 3.0, 8.0], 5.0), 2),
        ("dem_canh_bao([], 5.0) - list rỗng", lambda f: f([], 5.0), 0),
        ("dem_canh_bao([5.0], 5.0) - bằng ngưỡng vẫn đếm", lambda f: f([5.0], 5.0), 1),
        ("dem_canh_bao([5.0, 6.0], 5.0) - bằng ngưỡng ở phần tử đầu", lambda f: f([5.0, 6.0], 5.0), 1),
        ("dem_canh_bao([1.0, 2.0, 3.0], 2.5)", lambda f: f([1.0, 2.0, 3.0], 2.5), 2),
        ("hàm có gọi lại chính nó (đệ quy)", _tu_goi_lai, True),
    ]), "điều kiện dừng phải là list rỗng, vì list rỗng cũng là đầu vào hợp lệ; và đề yêu cầu <= nên giá trị bằng ngưỡng phải được đếm.")


# --------------------------------------------------------------------------
# Bài 3: Sắp xếp
# --------------------------------------------------------------------------

def kiem_tra_3_1(du_doan_3_1) -> bool:
    """du_doan_3_1 -> dict "a".."d": kết quả 4 dòng có lambda và comprehension."""
    vat_can = [("coc", 5.2), ("xe_may", 1.1), ("nguoi", 3.0), ("bien_bao", 8.5)]
    return _cham_du_doan("Bài 3.1 - Đọc lambda và comprehension", du_doan_3_1, {
        "a": ("sorted(vat_can, key=lambda vc: vc[1])[0][0]", sorted(vat_can, key=lambda vc: vc[1])[0][0],
              "vc[1] là khoảng cách. Sắp tăng dần, [0] lấy phần tử đầu, [0] lần nữa lấy tên của nó"),
        "b": ("[ten for ten, kc in vat_can if kc < 5.0]", [ten for ten, kc in vat_can if kc < 5.0],
              "giữ lại tên của các vật cản có kc < 5.0, theo đúng thứ tự trong vat_can"),
        "c": ("sorted(vat_can, key=lambda vc: len(vc[0]), reverse=True)[0][0]",
              sorted(vat_can, key=lambda vc: len(vc[0]), reverse=True)[0][0],
              "lần này key là len(vc[0]), độ dài của tên, và reverse=True xếp giảm dần"),
        "d": ('{ten: kc * 100 for ten, kc in vat_can}["nguoi"]', {ten: kc * 100 for ten, kc in vat_can}["nguoi"],
              'dict này có khoá là tên, giá trị là kc * 100. Lấy giá trị của khoá "nguoi"'),
    })


def _xep_giu_goc(f):
    goc = [{"ten": "coc", "khoang_cach": 5.2}, {"ten": "xe", "khoang_cach": 1.1}, {"ten": "nguoi", "khoang_cach": 3.0}]
    f(goc)
    return [vc["ten"] for vc in goc]


def kiem_tra_3_2(ham) -> bool:
    """sap_xep_vat_can(danh_sach) đã sửa -> list mới, tăng dần theo "khoang_cach" (Merge Sort, không dùng sorted/sort)."""
    a, b, c = {"ten": "a", "khoang_cach": 5.0}, {"ten": "b", "khoang_cach": 1.0}, {"ten": "c", "khoang_cach": 3.0}
    xe, coc, nguoi = {"ten": "xe", "khoang_cach": 2.0}, {"ten": "coc", "khoang_cach": 2.0}, {"ten": "nguoi", "khoang_cach": 0.5}
    return _vi_sao(_cham_kich_ban("Bài 3.2 - Sửa Merge Sort vật cản", ham, False, [
        ("3 vật cản a 5.0, b 1.0, c 3.0", lambda f: f([a, b, c]), [b, c, a]),
        ("danh sách rỗng", lambda f: f([]), []),
        ("1 phần tử", lambda f: f([{"ten": "solo", "khoang_cach": 2.0}]), [{"ten": "solo", "khoang_cach": 2.0}]),
        ("xe 2.0, coc 2.0, nguoi 0.5 - bằng nhau giữ thứ tự cũ", lambda f: f([xe, coc, nguoi]), [nguoi, xe, coc]),
        ("list gốc không đổi thứ tự (tên theo thứ tự cũ)", _xep_giu_goc, ["coc", "xe", "nguoi"]),
        ("không dùng sorted hay .sort()", lambda f: not ({"sorted", "sort"} & set(f.__code__.co_names)), True),
    ]), "thiếu `ket_qua.extend(phai[j:])` thì phần còn dư bên phải bị mất; `<` thay cho `<=` thì khi bằng nhau lại lấy bên phải trước, đảo thứ tự cũ.")


def _dap_an_3_3():
    mau = []
    with open(_duong_dan("imu.csv"), encoding="utf-8") as f:
        next(f)
        for dong in f:
            o = dong.strip().split(",")
            mau.append((float(o[0]), float(o[1])))
    return sorted(mau, key=lambda m: m[1])[:5]


def kiem_tra_3_3(phanh_manh_nhat) -> bool:
    """phanh_manh_nhat -> list 5 tuple (thoi_gian_s, ax) có ax nhỏ nhất (âm nhất) trong imu.csv, ax nhỏ nhất trước."""
    dap_an = _dap_an_3_3()
    co_list = isinstance(phanh_manh_nhat, list)
    cap = [("len(phanh_manh_nhat)", len(phanh_manh_nhat) if co_list else phanh_manh_nhat, 5)]
    for i, mau in enumerate(dap_an):
        thuc_te = phanh_manh_nhat[i] if co_list and len(phanh_manh_nhat) > i else None
        cap.append((f"phanh_manh_nhat[{i}]", thuc_te, mau))
    return kiem_tra_gia_tri("Bài 3.3 - Năm lần phanh mạnh nhất", cap)


# --------------------------------------------------------------------------
# Bài 4: Tìm kiếm nhị phân
# --------------------------------------------------------------------------

def kiem_tra_4_1(vet_4_1, ket_qua_4_1) -> bool:
    """Vết chạy co_ton_tai([100, ..., 400], 175): list (left, right, mid) mỗi vòng, và giá trị trả về."""
    return _cham_an_dap_an("Bài 4.1 - Vết chạy tìm nhị phân", [
        ("vet_4_1: (left, right, mid) của mỗi vòng while", vet_4_1, [(0, 6, 3), (0, 2, 1), (2, 2, 2)],
         "vòng đầu là (0, 6, 3). ds[mid] lớn hơn 175 thì right = mid - 1, nhỏ hơn thì left = mid + 1; dừng khi left > right"),
        ("ket_qua_4_1", ket_qua_4_1, False, "175 có nằm trong moc_log không?"),
    ], "sau vòng thứ ba, right = 1 nhỏ hơn left = 2, khoảng tìm rỗng, nên hàm kết luận không có 175.")


def _co_ton_tai_loi(ds, x):
    """Giống hệt hàm co_ton_tai_loi trong đề bài 4.2."""
    left, right = 0, len(ds) - 1
    while left < right:
        mid = (left + right) // 2
        if ds[mid] == x:
            return True
        elif ds[mid] < x:
            left = mid + 1
        else:
            right = mid - 1
    return False


def kiem_tra_4_2(ds_lam_sai, x_lam_sai) -> bool:
    """ds_lam_sai (list đã sắp), x_lam_sai (có trong list) sao cho co_ton_tai_loi trả False."""
    if ds_lam_sai is None:
        da_sap = co_x = tra_sai = None
    else:
        try:
            da_sap = isinstance(ds_lam_sai, list) and ds_lam_sai == sorted(ds_lam_sai)
            co_x = x_lam_sai in ds_lam_sai
            tra_sai = bool(da_sap and co_x) and _co_ton_tai_loi(ds_lam_sai, x_lam_sai) is False
        except Exception as loi:  # noqa: BLE001 - dữ liệu học viên có thể không so sánh được
            da_sap = co_x = tra_sai = f"lỗi {type(loi).__name__}: {loi}"
    return _vi_sao(kiem_tra_gia_tri("Bài 4.2 - Tìm đầu vào làm hàm sai", [
        ("ds_lam_sai là list đã sắp tăng dần", da_sap, True),
        ("x_lam_sai có trong ds_lam_sai", co_x, True),
        ("co_ton_tai_loi(ds_lam_sai, x_lam_sai) trả về False dù x có trong list", tra_sai, True),
    ]), "khi left == right vẫn còn đúng một phần tử chưa xét. `while left < right` dừng trước khi xét phần tử đó.")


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


def kiem_tra_4_3(ham) -> bool:
    """tim_nhi_phan(ds, x) đã sửa -> chỉ số của x trong ds đã sắp tăng dần, hoặc -1."""
    moc = [100, 150, 200, 250, 300, 350, 400]
    return _vi_sao(_cham_kich_ban("Bài 4.3 - Sửa hàm tìm nhị phân", ham, False, [
        ("tim_nhi_phan([100, ..., 400], 250)", lambda f: f(moc, 250), 3),
        ("tim_nhi_phan([100, ..., 400], 999) - không tồn tại", lambda f: f(moc, 999), -1),
        ("tim_nhi_phan([100], 100) - mảng 1 phần tử", lambda f: f([100], 100), 0),
        ("tim_nhi_phan([100, ..., 400], 100) - phần tử đầu", lambda f: f(moc, 100), 0),
        ("tim_nhi_phan([100, ..., 400], 400) - phần tử cuối", lambda f: f(moc, 400), 6),
        ("tim_nhi_phan([], 5) - list rỗng", lambda f: f([], 5), -1),
        ("1000 mốc: (chỉ số, so sánh không quá 40 lần)", _tim_trong_1000_moc, (742, True)),
    ]), "`/` cho ra float nên không làm chỉ số được; `while left < right` bỏ sót phần tử cuối cùng còn lại.")


def _dap_an_4_4():
    thoi_gian, khoang_cach = _doc_moc_lidar()
    moc_loi = []
    with open(_duong_dan("ma_loi.csv"), encoding="utf-8") as f:
        next(f)
        for dong in f:
            t, ma = dong.strip().split(",")
            if ma == "C0035":
                moc_loi.append(float(t))
    return moc_loi, [float(khoang_cach[thoi_gian.index(t)]) / 100 for t in moc_loi]


def kiem_tra_4_4(kc_luc_bao_loi) -> bool:
    """kc_luc_bao_loi -> list khoảng cách (m) LiDAR tại các mốc ECU báo mã C0035, theo thứ tự thời gian."""
    moc_loi, dap_an = _dap_an_4_4()
    co_list = isinstance(kc_luc_bao_loi, list)
    cap = [("len(kc_luc_bao_loi)", len(kc_luc_bao_loi) if co_list else kc_luc_bao_loi, len(dap_an))]
    for i, (t, kc) in enumerate(zip(moc_loi, dap_an)):
        thuc_te = kc_luc_bao_loi[i] if co_list and len(kc_luc_bao_loi) > i else None
        cap.append((f"kc_luc_bao_loi[{i}] (giây {t:.2f})", thuc_te, kc))
    return kiem_tra_gia_tri("Bài 4.4 - Khoảng cách lúc ECU báo lỗi", cap)


# --------------------------------------------------------------------------
# Bài 5: Bảng băm
# --------------------------------------------------------------------------

def _thong_ke(*cac_so, **tuy_chon):
    """Giống hệt hàm thong_ke trong đề bài 5.1."""
    ket_qua = sum(cac_so)
    if tuy_chon.get("trung_binh"):
        ket_qua = ket_qua / len(cac_so)
    return round(ket_qua, tuy_chon.get("lam_tron", 2))


def _so_khoa_moi_ngan(kich_thuoc=4, **cac_cap):
    """Số cặp trong mỗi ngăn sau khi tao_bang(kich_thuoc, **cac_cap) của đề bài 5.1."""
    bang = [[] for _ in range(kich_thuoc)]
    for khoa, gia_tri in cac_cap.items():
        bang[sum(ord(c) for c in khoa) % kich_thuoc].append((khoa, gia_tri))
    return [len(ngan) for ngan in bang]


def kiem_tra_5_1(du_doan_5_1) -> bool:
    """du_doan_5_1 -> dict "a".."e": kết quả các lời gọi có *args, **kwargs."""
    return _cham_du_doan("Bài 5.1 - Đọc *args và **kwargs", du_doan_5_1, {
        "a": ("thong_ke(4, 3, 2)", _thong_ke(4, 3, 2),
              'tuy_chon rỗng nên tuy_chon.get("trung_binh") là None, nhánh if không chạy'),
        "b": ("thong_ke(4, 3, 2, trung_binh=True)", _thong_ke(4, 3, 2, trung_binh=True),
              "có trung_binh=True nên tổng được chia cho số phần tử của cac_so"),
        "c": ("thong_ke(10, 3, trung_binh=True, lam_tron=1)", _thong_ke(10, 3, trung_binh=True, lam_tron=1),
              "cac_so là (10, 3). Tính trung bình rồi làm tròn 1 chữ số"),
        "d": ("[len(ngan) for ngan in bb.bang]", _so_khoa_moi_ngan(P0113=4, C0035=3, U0121=2),
              "list có 4 số, mỗi số là số cặp trong một ngăn. Xem lại ví dụ hàm băm: mỗi mã rơi vào ngăn nào trong 4 ngăn"),
        "e": ('bb.get("U0121")', 2, "get trả về giá trị đã insert cho khoá đó"),
    })


# --------------------------------------------------------------------------
# Dự án tuần 5 - Bảng băm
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
    if so_kich_ban == 8:
        bb = TenLop()
        bb.insert("a", 1)
        return len([ngan for ngan in bb.bang if len(ngan) > 0])
    raise ValueError(f"kịch bản không hợp lệ: {so_kich_ban}")


def kiem_tra_du_an(TenLop) -> bool:
    """class BangBam bằng list (KHÔNG dùng dict/set có sẵn của Python).

    __init__(self, kich_thuoc=16) -> self.bang là list gồm kich_thuoc ngăn rỗng riêng biệt
    insert(self, khoa, gia_tri) -> nếu khoa đã tồn tại thì GHI ĐÈ giá trị, không thêm trùng
    get(self, khoa) -> giá trị, hoặc None nếu không tồn tại
    delete(self, khoa) -> True nếu xoá được, False nếu khoá không tồn tại
    """
    ham = (lambda so: _chay_kich_ban_bb(TenLop, so)) if isinstance(TenLop, type) else None
    return _vi_sao(kiem_tra(
        "Dự án tuần 5 (phần 1) - Sửa class BangBam",
        ham,
        [
            Case(args=(1,), expected=1, mo_ta="insert rồi get"),
            Case(args=(2,), expected=None, mo_ta="get khoá không tồn tại"),
            Case(args=(3,), expected=2, mo_ta="insert 2 lần cùng khoá -> ghi đè"),
            Case(args=(4,), expected=(True, None), mo_ta="xoá rồi get lại phải ra None"),
            Case(args=(5,), expected=False, mo_ta="xoá khoá không tồn tại"),
            Case(args=(6,), expected=(1, 2), mo_ta="2 khoá cùng ngăn (xung đột) vẫn phải lấy đúng giá trị từng khoá"),
            Case(args=(7,), expected=("list", 8), mo_ta="BangBam(kich_thuoc=8).bang là list gồm 8 ngăn"),
            Case(args=(8,), expected=1, mo_ta="insert 1 khoá: chỉ 1 ngăn khác rỗng (các ngăn phải là list riêng)"),
        ],
    ), "`[[]] * n` là n lần cùng một list; insert phải tìm khoá trước rồi mới append; delete chỉ trả True khi thật sự tìm thấy khoá.")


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
