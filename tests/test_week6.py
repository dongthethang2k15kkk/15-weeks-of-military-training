"""Bộ test tuần 6 - Cây, đồ thị và quy hoạch động.

  - Bài đoán kết quả, điền vết chạy (🔍 📝): kiem_tra_* nhận dict hoặc list học viên gán, chấm bằng cham_an_dap_an
    (không in đáp án).
  - Bài sửa lỗi (🐞): kiem_tra_* nhận HÀM, tự gọi với nhiều đầu vào.
  - Bài đọc file (📡): đáp án tính từ chính file trong data/.
"""

from __future__ import annotations

import sys

try:
    from .runner import Case, cham_an_dap_an, kiem_tra, kiem_tra_gia_tri, thu, vi_sao  # noqa: F401 - thu cho notebook import
except ImportError:  # khi chạy trực tiếp trong Colab, không qua package
    from runner import Case, cham_an_dap_an, kiem_tra, kiem_tra_gia_tri, thu, vi_sao  # noqa: F401


def _tien_ich():
    try:
        from . import tien_ich_du_lieu
    except ImportError:  # khi chạy trực tiếp trong Colab, không qua package
        import tien_ich_du_lieu
    return tien_ich_du_lieu


def _duong_dan(ten_file):
    return str(_tien_ich().duong_dan_data(ten_file))


def _cham(ten_bai, doi_tuong, cac_kich_ban):
    """doi_tuong: tuple các hàm của học viên. cac_kich_ban: list (mô tả, hàm nhận *doi_tuong, mong đợi)."""
    if not all(callable(d) for d in doi_tuong):
        return kiem_tra(ten_bai, None, [])
    cases = [Case(args=(kich_ban,), expected=mong_doi, mo_ta=mo_ta) for mo_ta, kich_ban, mong_doi in cac_kich_ban]
    return kiem_tra(ten_bai, lambda kich_ban: kich_ban(*doi_tuong), cases)


# --------------------------------------------------------------------------
# Cây dùng để chấm (độc lập với class của học viên)
# --------------------------------------------------------------------------

class _Nut:
    def __init__(self, gia_tri):
        self.gia_tri = gia_tri
        self.trai = None
        self.phai = None


def _chen(goc, gia_tri):
    if goc is None:
        return _Nut(gia_tri)
    if gia_tri < goc.gia_tri:
        goc.trai = _chen(goc.trai, gia_tri)
    else:
        goc.phai = _chen(goc.phai, gia_tri)
    return goc


def _xay(ds):
    goc = None
    for gia_tri in ds:
        goc = _chen(goc, gia_tri)
    return goc


def _cao(goc):
    return 0 if goc is None else 1 + max(_cao(goc.trai), _cao(goc.phai))


def _trung_thu_tu(goc):
    return [] if goc is None else _trung_thu_tu(goc.trai) + [goc.gia_tri] + _trung_thu_tu(goc.phai)


def _cac_la(goc):
    if goc is None:
        return []
    if goc.trai is None and goc.phai is None:
        return [goc.gia_tri]
    return _cac_la(goc.trai) + _cac_la(goc.phai)


DS_CAY_1_1 = [8, 3, 10, 1, 6, 14, 4, 7, 13]


# --------------------------------------------------------------------------
# Bài 1: Cây và BST
# --------------------------------------------------------------------------

def kiem_tra_1_1(du_doan_1_1) -> bool:
    """du_doan_1_1 -> dict "a".."d": kết quả 4 biểu thức trên cây dựng từ DS_CAY_1_1."""
    goc = _xay(DS_CAY_1_1)
    return _cham_du_doan("Bài 1.1 - Đọc cây BST", du_doan_1_1, {
        "a": ("goc.trai.phai.gia_tri", goc.trai.phai.gia_tri,
              "goc là 8. Đi theo từng bước: 3 rẽ trái từ 8, rồi nhìn xem 6 rẽ phải hay trái từ 3 (6 >= 3)"),
        "b": ("chieu_cao(goc)", _cao(goc),
              "chiều cao là số nút trên đường dài nhất từ gốc xuống lá. Tìm đường qua 4 và 7 từ gốc"),
        "c": ("cac_la(goc)", _cac_la(goc),
              "lá là nút không có con. 14 còn con trái là 13 nên không phải lá. Đọc từ nhánh trái sang nhánh phải"),
        "d": ("duyet_trung_thu_tu(goc)", _trung_thu_tu(goc),
              "duyệt nhánh trái, rồi nút hiện tại, rồi nhánh phải. Kết quả của BST luôn có một đặc điểm dễ nhận ra"),
    }, "duyệt trung thứ tự trên BST cho ra list đã sắp tăng dần, vì mọi giá trị bên trái nhỏ hơn nút, bên phải lớn hơn hoặc bằng.")


def _cham_du_doan(ten_bai, du_doan, dap_an, giai_thich=""):
    """Bài đoán kết quả. du_doan: dict của học viên. dap_an: dict khoá -> (nhãn, giá trị đúng, gợi ý)."""
    if not isinstance(du_doan, dict):
        du_doan = {}
    cap = [(f'"{khoa}": {nhan}', du_doan.get(khoa), dung, goi_y) for khoa, (nhan, dung, goi_y) in dap_an.items()]
    return cham_an_dap_an(ten_bai, cap, giai_thich)


def _vet_chen(goc, gia_tri):
    """Đi như chen_vd nhưng không chèn: (list gia_tri các nút đã so sánh, "trai"/"phai" ở nút cuối)."""
    da_so, nut = [], goc
    while True:
        da_so.append(nut.gia_tri)
        ben = "trai" if gia_tri < nut.gia_tri else "phai"
        tiep = nut.trai if ben == "trai" else nut.phai
        if tiep is None:
            return da_so, ben
        nut = tiep


def kiem_tra_1_2(cac_nut_da_so, ben_nao) -> bool:
    """Chèn 5 vào cây của bài 1.1: các gia_tri đã so sánh qua (theo thứ tự) và 5 thành con bên nào của nút cuối."""
    da_so_dung, ben_dung = _vet_chen(_xay(DS_CAY_1_1), 5)
    return cham_an_dap_an("Bài 1.2 - Vết chạy chèn số 5", [
        ("cac_nut_da_so (giá trị các nút mà 5 được so sánh, từ gốc xuống)", cac_nut_da_so, da_so_dung,
         "bắt đầu ở gốc 8. 5 < 8 thì sang nút nào? tới nút đó, so tiếp. Dừng khi gặp chỗ trống (None). "
         "Nhớ các số chèn trước 5 đều đã nằm trong cây"),
        ("ben_nao (5 thành con bên nào của nút cuối cùng trong list trên)", ben_nao, ben_dung,
         "so 5 với nút cuối trong cac_nut_da_so: nhỏ hơn thì rẽ trái, lớn hơn hoặc bằng thì rẽ phải"),
    ], "5 nhỏ hơn 8 nên sang trái tới 3; 5 lớn hơn hoặc bằng 3 nên sang phải tới 6; 5 nhỏ hơn 6 nên sang trái tới 4 "
       "(4 đã được chèn trước, là con trái của 6); 5 lớn hơn hoặc bằng 4 nên rẽ phải, ô phải của 4 đang trống, nút mới nằm ở đó.")


def _dung_cay(chen_bst, ds):
    goc = None
    for gia_tri in ds:
        goc = chen_bst(goc, gia_tri)
    return goc


def kiem_tra_1_3(chen_bst, tim_nho_nhat) -> bool:
    """chen_bst(goc, gia_tri) -> nút gốc sau khi chèn (đệ quy); tim_nho_nhat(goc) -> giá trị nhỏ nhất."""

    def trung_thu_tu_cua(ds):
        return _trung_thu_tu(_dung_cay(chen_bst, ds))

    def nho_nhat_cua(ds):
        return tim_nho_nhat(_dung_cay(chen_bst, ds))

    def nut_dau(c, t):
        goc = chen_bst(None, 5)
        return (goc.gia_tri, goc.trai, goc.phai)

    return vi_sao(_cham("Bài 1.3 - Sửa chen_bst và tim_nho_nhat", (chen_bst, tim_nho_nhat), [
        ("chen_bst(None, 5) tạo nút gốc 5 chưa có con", nut_dau, (5, None, None)),
        ("chèn 5, 3, 8, 1, 4: duyệt trung thứ tự", lambda c, t: trung_thu_tu_cua([5, 3, 8, 1, 4]), [1, 3, 4, 5, 8]),
        ("chèn 5, 3, 8, 1, 4: nhỏ nhất", lambda c, t: nho_nhat_cua([5, 3, 8, 1, 4]), 1),
        ("cây chỉ có 1 nút", lambda c, t: nho_nhat_cua([10]), 10),
        ("toàn giá trị trùng nhau: duyệt trung thứ tự", lambda c, t: trung_thu_tu_cua([7, 7, 7]), [7, 7, 7]),
        ("cây nhiều tầng: nhỏ nhất", lambda c, t: nho_nhat_cua([20, 10, 30, 5, 15, 25, 35, 1]), 1),
        ("cây nhiều tầng: duyệt trung thứ tự", lambda c, t: trung_thu_tu_cua([20, 10, 30, 5, 15, 25, 35, 1]),
         [1, 5, 10, 15, 20, 25, 30, 35]),
    ]), "chen_bst gọi đệ quy rồi phải gán kết quả lại vào goc.trai hoặc goc.phai, nếu không nút mới bị bỏ đi; "
        "nhỏ nhất nằm ở cuối đường rẽ trái, không phải rẽ phải.")


def _cao_tu_list(ds, so_phan_tu):
    """Chiều cao cây dựng từ ds, hoặc None nếu ds không hợp lệ."""
    if not isinstance(ds, list) or len(ds) != so_phan_tu:
        return None
    if any(isinstance(x, bool) or not isinstance(x, (int, float)) for x in ds):
        return None
    return _cao(_xay(ds))


def kiem_tra_1_4(ds_suy_bien, ds_can_doi) -> bool:
    """ds_suy_bien: 5 số, cây cao 5. ds_can_doi: 7 số, cây cao 3."""
    return vi_sao(kiem_tra_gia_tri("Bài 1.4 - Tìm dữ liệu làm cây thành chuỗi và cây thấp", [
        ("ds_suy_bien là list đúng 5 số", len(ds_suy_bien) if isinstance(ds_suy_bien, list) else ds_suy_bien, 5),
        ("chiều cao cây dựng từ ds_suy_bien", _cao_tu_list(ds_suy_bien, 5), 5),
        ("ds_can_doi là list đúng 7 số", len(ds_can_doi) if isinstance(ds_can_doi, list) else ds_can_doi, 7),
        ("chiều cao cây dựng từ ds_can_doi", _cao_tu_list(ds_can_doi, 7), 3),
    ]), "mỗi số chèn sau đều lớn hơn mọi số trước thì luôn rẽ phải, cây thành chuỗi. Cây 7 nút cao 3 phải đầy đủ: "
        "số ở giữa chèn trước, rồi hai số ở giữa của mỗi nửa, rồi bốn số còn lại.")


def _doc_toc_do():
    toc_do = []
    with open(_duong_dan("obd.csv"), encoding="utf-8") as f:
        next(f)
        for dong in f:
            toc_do.append(int(dong.split(",")[1]))
    return toc_do


def kiem_tra_1_5(cao_theo_thoi_gian, cao_da_sap) -> bool:
    """Chiều cao BST dựng từ 181 tốc độ theo thời gian, và từ các tốc độ khác nhau đã sắp tăng dần."""
    toc_do = _doc_toc_do()
    return kiem_tra_gia_tri("Bài 1.5 - Chiều cao cây từ tốc độ chuyến xe", [
        ("cao_theo_thoi_gian (181 tốc độ theo thứ tự thời gian)", cao_theo_thoi_gian, _cao(_xay(toc_do))),
        ("cao_da_sap (các tốc độ khác nhau, sắp tăng dần)", cao_da_sap, _cao(_xay(sorted(set(toc_do))))),
    ])


# --------------------------------------------------------------------------
# Bài 2: Đồ thị và DFS
# --------------------------------------------------------------------------

MANG_ECU = {
    "ECU": ["CAN", "Pin"],
    "CAN": ["ECU", "ABS", "LiDAR", "GPS"],
    "ABS": ["CAN", "BanhTruoc"],
    "BanhTruoc": ["ABS"],
    "LiDAR": ["CAN"],
    "GPS": ["CAN"],
    "Pin": ["ECU"],
}

MANG_KHONG_CAN = {
    "ECU": ["Pin"],
    "ABS": ["BanhTruoc"],
    "BanhTruoc": ["ABS"],
    "LiDAR": [],
    "GPS": [],
    "Pin": ["ECU"],
}

MANG_LUOI_DUONG = {
    "Nut A": ["Nut B", "Nut C"],
    "Nut B": ["Nut A", "Nut D"],
    "Nut C": ["Nut A", "Nut D"],
    "Nut D": ["Nut B", "Nut C", "Dich"],
}


def _sao_mang(mang):
    return {ten: list(ke) for ten, ke in mang.items()}


def _dem_dinh(do_thi, dinh, da_tham):
    da_tham.add(dinh)
    for lang_gieng in do_thi.get(dinh, []):
        if lang_gieng not in da_tham:
            _dem_dinh(do_thi, lang_gieng, da_tham)
    return len(da_tham)


def _thu_tu_dfs(do_thi, dinh, da_tham, thu_tu):
    da_tham.add(dinh)
    thu_tu.append(dinh)
    for lang_gieng in do_thi.get(dinh, []):
        if lang_gieng not in da_tham:
            _thu_tu_dfs(do_thi, lang_gieng, da_tham, thu_tu)
    return thu_tu


def kiem_tra_2_1(du_doan_2_1) -> bool:
    """du_doan_2_1 -> dict "a".."d": kết quả 4 biểu thức trên mang_ecu."""
    return _cham_du_doan("Bài 2.1 - Đọc đồ thị mạng ECU", du_doan_2_1, {
        "a": ('len(mang_ecu["CAN"])', len(MANG_ECU["CAN"]), "đếm số phần tử trong list kề của CAN"),
        "b": ('"CAN" in mang_ecu["ABS"]', "CAN" in MANG_ECU["ABS"], "xem list kề của ABS có tên CAN không"),
        "c": ('dem_so_dinh_toi_duoc(mang_ecu, "ECU")', _dem_dinh(MANG_ECU, "ECU", set()),
              "từ ECU đi theo các cạnh, mạng này có thể tới những module nào? Đếm cả ECU"),
        "d": ('dem_so_dinh_toi_duoc(mang_khong_can, "ECU")', _dem_dinh(MANG_KHONG_CAN, "ECU", set()),
              "trong mang_khong_can, list kề của ECU chứa gì? Từ những đỉnh đó đi tiếp được tới đâu?"),
    }, "đồ thị vô hướng ghi mỗi cạnh hai lần, nên CAN có ABS thì ABS có CAN. Bỏ CAN thì ECU chỉ còn nối được tới Pin.")


def kiem_tra_2_2(thu_tu_tham) -> bool:
    """Thứ tự các đỉnh được thăm khi duyet_dfs từ ECU trên mang_ecu."""
    return cham_an_dap_an("Bài 2.2 - Vết chạy DFS trên mạng ECU", [
        ("thu_tu_tham (các đỉnh theo thứ tự được thăm, bắt đầu từ ECU)", thu_tu_tham,
         _thu_tu_dfs(MANG_ECU, "ECU", set(), []),
         "mỗi lần thăm một đỉnh, thử các đỉnh kề của nó theo đúng thứ tự trong list, đỉnh nào chưa thăm thì đi sâu vào đó "
         "trước khi quay lại đỉnh kề tiếp theo"),
    ], "DFS đi sâu hết một nhánh rồi mới quay lại: từ CAN đi thẳng xuống ABS rồi BanhTruoc, xong mới sang LiDAR, GPS; Pin chỉ được thăm sau khi mọi nhánh của CAN đã xong.")


def kiem_tra_2_3(ham) -> bool:
    """dem_so_dinh_toi_duoc(do_thi, dinh_bat_dau, da_tham=None) đã sửa -> số đỉnh đi tới được, kể cả đỉnh bắt đầu."""
    return vi_sao(_cham("Bài 2.3 - Sửa hàm đếm đỉnh đi tới được", (ham,), [
        ("mang_ecu từ ECU", lambda f: f(_sao_mang(MANG_ECU), "ECU"), 7),
        ("mang_luoi_duong từ Nut A (Dich chỉ xuất hiện trong list kề, không có khoá riêng)",
         lambda f: f(_sao_mang(MANG_LUOI_DUONG), "Nut A"), 5),
        ("mang_khong_can từ ECU", lambda f: f(_sao_mang(MANG_KHONG_CAN), "ECU"), 2),
        ("đồ thị một đỉnh không có cạnh nào", lambda f: f({"A": []}, "A"), 1),
        ("đỉnh bắt đầu không có trong đồ thị", lambda f: f({"A": ["B"], "B": ["A"]}, "C"), 1),
        ("gọi lần hai trên đồ thị khác vẫn đúng (không dùng chung set cũ)",
         lambda f: (f(_sao_mang(MANG_KHONG_CAN), "ECU"), f(_sao_mang(MANG_ECU), "ECU")), (2, 7)),
    ]), "da_tham phải là một set dùng chung cho mọi lớp đệ quy; tạo set mới ở mỗi lớp thì đỉnh đã thăm bị quên và đồ thị "
        "có chu trình lặp mãi. do_thi[dinh] báo KeyError với đỉnh chỉ có trong list kề, do_thi.get(dinh, []) thì không.")


def kiem_tra_2_4(ham) -> bool:
    """tim_tat_ca_duong_di(do_thi, diem_dau, diem_cuoi, duong_di=None) -> list các đường đi theo thứ tự DFS."""
    return kiem_tra(
        "Bài 2.4 - Tìm tất cả đường đi bằng DFS",
        ham,
        [
            Case(
                args=({"A": ["B", "C"], "B": ["A", "D"], "C": ["A", "D"], "D": ["B", "C", "E"]}, "A", "E"),
                expected=[["A", "B", "D", "E"], ["A", "C", "D", "E"]],
                mo_ta="tim_tat_ca_duong_di(đồ thị 5 đỉnh, A, E) - hai đường",
            ),
            Case(
                args=({"A": ["B"], "B": ["A"]}, "A", "A"),
                expected=[["A"]],
                mo_ta="điểm đầu trùng điểm cuối",
            ),
            Case(
                args=({"A": ["B"], "B": []}, "A", "C"),
                expected=[],
                mo_ta="không có đường đi nào tới đích",
            ),
            Case(
                args=(_sao_mang(MANG_ECU), "ECU", "BanhTruoc"),
                expected=[["ECU", "CAN", "ABS", "BanhTruoc"]],
                mo_ta="mang_ecu từ ECU tới BanhTruoc - chỉ một đường",
            ),
            Case(
                args=(_sao_mang(MANG_LUOI_DUONG), "Nut A", "Dich"),
                expected=[["Nut A", "Nut B", "Nut D", "Dich"], ["Nut A", "Nut C", "Nut D", "Dich"]],
                mo_ta="mang_luoi_duong từ Nut A tới Dich - hai đường, không dùng chung list giữa các nhánh",
            ),
        ],
    )


# --------------------------------------------------------------------------
# Bài 3: Quy hoạch động, memoization
# --------------------------------------------------------------------------

def _fib_khong_cache(n, nhat_ky):
    nhat_ky.append(n)
    if n <= 1:
        return n
    return _fib_khong_cache(n - 1, nhat_ky) + _fib_khong_cache(n - 2, nhat_ky)


def _fib_co_cache(n, cache, nhat_ky):
    nhat_ky.append(n)
    if n in cache:
        return cache[n]
    ket_qua = n if n <= 1 else _fib_co_cache(n - 1, cache, nhat_ky) + _fib_co_cache(n - 2, cache, nhat_ky)
    cache[n] = ket_qua
    return ket_qua


def kiem_tra_3_1(du_doan_3_1) -> bool:
    """du_doan_3_1 -> dict "a", "b", "c": số lần fib(2) bị gọi trong fib(5); số lời gọi fib(6) không cache và có cache."""
    nhat_ky_5, nhat_ky_6, nhat_ky_cache = [], [], []
    _fib_khong_cache(5, nhat_ky_5)
    _fib_khong_cache(6, nhat_ky_6)
    _fib_co_cache(6, {}, nhat_ky_cache)
    return _cham_du_doan("Bài 3.1 - Đọc số lời gọi của fib", du_doan_3_1, {
        "a": ("số lần fib(2) được gọi khi chạy fib(5) không cache", nhat_ky_5.count(2),
              "vẽ cây lời gọi của fib(5): fib(5) gọi fib(4) và fib(3), mỗi cái lại gọi tiếp. Đếm các nút fib(2)"),
        "b": ("số lời gọi khi chạy fib(6) không cache", len(nhat_ky_6),
              "số lời gọi của n bằng 1 + số lời gọi của n - 1 + số lời gọi của n - 2. fib(0) và fib(1) mỗi cái 1 lời gọi"),
        "c": ("số lời gọi khi chạy fib(6) có cache (tính cả lời gọi trúng cache)", len(nhat_ky_cache),
              "mỗi giá trị n từ 2 trở lên được tính đầy đủ một lần, và mỗi lần như vậy gọi hai lời gọi con, "
              "một trong hai thường trúng cache ngay"),
    }, "không cache thì cây lời gọi nở ra gần gấp đôi sau mỗi bước, có cache thì mỗi giá trị chỉ tính một lần nên số lời gọi tăng đều.")


class _CacheGhi(dict):
    """dict ghi lại thứ tự các khoá được ghi vào."""

    def __init__(self):
        super().__init__()
        self.thu_tu = []

    def __setitem__(self, khoa, gia_tri):
        self.thu_tu.append(khoa)
        super().__setitem__(khoa, gia_tri)


def _so_cach_leo_thang(n, cache):
    if n in cache:
        return cache[n]
    if n <= 1:
        return 1
    ket_qua = _so_cach_leo_thang(n - 1, cache) + _so_cach_leo_thang(n - 2, cache)
    cache[n] = ket_qua
    return ket_qua


def kiem_tra_3_2(thu_tu_ghi_cache, cache_4) -> bool:
    """Chạy so_cach_leo_thang(4, cache): thứ tự các khoá được ghi vào cache, và cache[4]."""
    cache = _CacheGhi()
    _so_cach_leo_thang(4, cache)
    return cham_an_dap_an("Bài 3.2 - Vết chạy cache của so_cach_leo_thang(4)", [
        ("thu_tu_ghi_cache (các khoá n theo thứ tự được ghi vào cache)", thu_tu_ghi_cache, cache.thu_tu,
         "lời gọi nào chạm điều kiện dừng n <= 1 thì không ghi cache. Lớp nào xong trước thì ghi trước: lớp sâu nhất ghi đầu tiên"),
        ("cache_4 (giá trị cache[4] sau khi chạy xong)", cache_4, cache[4],
         "cache[4] = cache[3] + cache[2]; tính từ n = 2 lên"),
    ], "so_cach_leo_thang(4) đi xuống tới n = 1 và 0, quay lên ghi cache[2], cache[3]; khi tính n = 4 thì cache[2] đã có sẵn, "
       "nên n = 2 chỉ được tính một lần.")


def _dem_loi_goi(ham, *tham_so):
    """Gọi ham(*tham_so), trả về (kết quả, số lần chính hàm đó được gọi)."""
    dem = [0]
    ma = getattr(ham, "__code__", None)

    def theo_doi(khung, su_kien, doi_so):
        if su_kien == "call" and khung.f_code is ma:
            dem[0] += 1

    sys.setprofile(theo_doi)
    try:
        ket_qua = ham(*tham_so)
    finally:
        sys.setprofile(None)
    return ket_qua, dem[0]


def kiem_tra_3_3(ham) -> bool:
    """so_cach_leo_thang(n, cache=None) đã sửa: cach(0) = cach(1) = 1, cache dùng chung nên số lời gọi tăng đều."""

    def so_loi_goi_n25(f):
        ket_qua, so_goi = _dem_loi_goi(f, 25)
        return (ket_qua, so_goi <= 100)

    return vi_sao(_cham("Bài 3.3 - Sửa hàm đếm cách leo thang có cache", (ham,), [
        ("so_cach_leo_thang(0)", lambda f: f(0), 1),
        ("so_cach_leo_thang(1)", lambda f: f(1), 1),
        ("so_cach_leo_thang(5)", lambda f: f(5), 8),
        ("so_cach_leo_thang(10)", lambda f: f(10), 89),
        ("so_cach_leo_thang(25): (kết quả, số lời gọi không quá 100)", so_loi_goi_n25, (121393, True)),
    ]), "điều kiện dừng phải trả 1 cho n = 0 và n = 1; cache phải là một dict truyền xuống mọi lớp, tạo cache = {} mới "
        "ở mỗi lớp thì mỗi lời gọi lại tính từ đầu và số lời gọi nở theo cấp số nhân.")


# --------------------------------------------------------------------------
# Dự án tuần 6 - Mạng ECU của xe
# --------------------------------------------------------------------------

def _tap_toi_duoc(do_thi, dinh, da_tham=None):
    if da_tham is None:
        da_tham = set()
    da_tham.add(dinh)
    for lang_gieng in do_thi.get(dinh, []):
        if lang_gieng not in da_tham:
            _tap_toi_duoc(do_thi, lang_gieng, da_tham)
    return da_tham


def _module_mat_lien_lac(mang, module_hong):
    mang_con_lai = dict(mang)
    del mang_con_lai[module_hong]
    return set(mang_con_lai) - _tap_toi_duoc(mang_con_lai, "ECU")


def kiem_tra_du_an(ham) -> bool:
    """module_mat_lien_lac(mang, module_hong) -> tập module không còn đi tới được từ ECU khi module_hong hỏng.

    Không được sửa mạng của người gọi.
    """

    def mat(f, module):
        return f(_sao_mang(MANG_ECU), module)

    def hai_lan(f):
        mang = _sao_mang(MANG_ECU)
        return (f(mang, "ABS"), f(mang, "CAN"))

    def mang_con_nguyen(f):
        mang = _sao_mang(MANG_ECU)
        f(mang, "CAN")
        return mang == MANG_ECU

    return vi_sao(_cham("Dự án tuần 6 (phần 1) - Sửa hàm module_mat_lien_lac", (ham,), [
        ("ABS hỏng", lambda f: mat(f, "ABS"), {"BanhTruoc"}),
        ("CAN hỏng", lambda f: mat(f, "CAN"), {"ABS", "BanhTruoc", "LiDAR", "GPS"}),
        ("Pin hỏng", lambda f: mat(f, "Pin"), set()),
        ("BanhTruoc hỏng", lambda f: mat(f, "BanhTruoc"), set()),
        ("ECU hỏng", lambda f: mat(f, "ECU"), {"CAN", "ABS", "BanhTruoc", "LiDAR", "GPS", "Pin"}),
        ("gọi hai lần trên cùng một mạng: ABS rồi CAN", hai_lan,
         ({"BanhTruoc"}, {"ABS", "BanhTruoc", "LiDAR", "GPS"})),
        ("mạng truyền vào không bị đổi sau khi gọi", mang_con_nguyen, True),
    ]), "mang_con_lai = mang không chép gì cả, hai tên cùng trỏ vào một dict, nên del xoá luôn module khỏi mạng của người gọi. "
        "dict(mang) chép ra một dict mới.")


MODULE_THEO_MA = {"U0121": "ABS", "C0035": "BanhTruoc", "P0562": "Pin"}


def _dap_an_du_an_2():
    tong = so_dong = 0
    with open(_duong_dan("ma_loi.csv"), encoding="utf-8") as f:
        next(f)
        for dong in f:
            ma = dong.strip().split(",")[1]
            if ma in MODULE_THEO_MA:
                so_dong += 1
                tong += len(_module_mat_lien_lac(MANG_ECU, MODULE_THEO_MA[ma]))
    return tong, so_dong


def kiem_tra_du_an_2(tong_mat_lien_lac, so_dong_da_tinh) -> bool:
    """tong_mat_lien_lac: tổng số module mất liên lạc qua các dòng mã lỗi có trong bảng; so_dong_da_tinh: số dòng đó."""
    tong, so_dong = _dap_an_du_an_2()
    return kiem_tra_gia_tri("Dự án tuần 6 (phần 2) - Mã lỗi và module mất liên lạc", [
        ("so_dong_da_tinh (số dòng ma_loi.csv có mã nằm trong module_theo_ma)", so_dong_da_tinh, so_dong),
        ("tong_mat_lien_lac (cộng số module mất liên lạc của từng dòng đó)", tong_mat_lien_lac, tong),
    ])
