"""Bộ test tuần 4 - Kế thừa, đa hình & Cấu trúc dữ liệu tuyến tính.

  - Bài viết hàm: kiem_tra_* nhận HÀM, tự gọi với nhiều đầu vào.
  - Bài viết class: kiem_tra_* nhận CLASS, tự tạo object và gọi phương thức theo từng kịch bản.
  - Bài đọc file (📡): đáp án tính từ chính file trong data/.
"""

from __future__ import annotations

import csv
from collections import deque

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


def _cham_kich_ban(ten_bai, cac_lop, cac_kich_ban):
    """cac_lop: tuple các class cần có. cac_kich_ban: list (mô tả, hàm nhận *cac_lop, mong đợi | lớp lỗi mong đợi)."""
    if not all(isinstance(L, type) for L in cac_lop):
        return kiem_tra(ten_bai, None, [])
    cases = []
    for mo_ta, kich_ban, mong_doi in cac_kich_ban:
        if isinstance(mong_doi, type) and issubclass(mong_doi, BaseException):
            cases.append(Case(args=(kich_ban,), raises=mong_doi, mo_ta=mo_ta))
        else:
            cases.append(Case(args=(kich_ban,), expected=mong_doi, mo_ta=mo_ta))
    return kiem_tra(ten_bai, lambda kich_ban: kich_ban(*cac_lop), cases)


def _co_lop_cha_ten(L, ten):
    return any(c.__name__ == ten for c in L.__mro__[1:])


# --------------------------------------------------------------------------
# Bài 1: Kế thừa
# --------------------------------------------------------------------------

def kiem_tra_1_1(CamBien, CamBienKhoangCach) -> bool:
    """CamBien(ten, tan_so_hz): chu_ky_s(), mo_ta(). CamBienKhoangCach(CamBien) thêm tam_toi_da_m, ghi đè mo_ta(), trong_tam(kc)."""

    def lidar(A, B):
        return B("lidar_truoc", 20, 12.0)

    return _cham_kich_ban("Bài 1.1 - Lớp CamBien và lớp con CamBienKhoangCach", (CamBien, CamBienKhoangCach), [
        ('CamBien("imu", 50).chu_ky_s()', lambda A, B: A("imu", 50).chu_ky_s(), 0.02),
        ('CamBien("imu", 50).mo_ta()', lambda A, B: A("imu", 50).mo_ta(), "imu 50 Hz"),
        ("CamBienKhoangCach kế thừa CamBien", lambda A, B: issubclass(B, A), True),
        ('lidar = CamBienKhoangCach("lidar_truoc", 20, 12.0): (ten, tan_so_hz, tam_toi_da_m)',
         lambda A, B: (lidar(A, B).ten, lidar(A, B).tan_so_hz, lidar(A, B).tam_toi_da_m), ("lidar_truoc", 20, 12.0)),
        ("lidar.chu_ky_s() - dùng của lớp cha", lambda A, B: lidar(A, B).chu_ky_s(), 0.05),
        ("CamBienKhoangCach không viết lại chu_ky_s", lambda A, B: "chu_ky_s" in vars(B), False),
        ("lidar.mo_ta() - ghi đè, dùng super().mo_ta()", lambda A, B: lidar(A, B).mo_ta(),
         "lidar_truoc 20 Hz, tam 12.0 m"),
        ("isinstance(lidar, CamBien)", lambda A, B: isinstance(lidar(A, B), A), True),
        ("lidar.trong_tam(8.2)", lambda A, B: lidar(A, B).trong_tam(8.2), True),
        ("lidar.trong_tam(12.0) - đúng tầm tối đa", lambda A, B: lidar(A, B).trong_tam(12.0), True),
        ("lidar.trong_tam(15.5)", lambda A, B: lidar(A, B).trong_tam(15.5), False),
        ("lidar.trong_tam(0.05) - dưới tầm tối thiểu 0.1 m", lambda A, B: lidar(A, B).trong_tam(0.05), False),
    ])


def kiem_tra_1_2(LoiNgoaiTam, doc_khoang_cach) -> bool:
    """class LoiNgoaiTam(Exception); doc_khoang_cach(o) -> float, ô hỏng thì ValueError, ngoài 0.1-12.0 thì LoiNgoaiTam."""
    if not (isinstance(LoiNgoaiTam, type) and callable(doc_khoang_cach)):
        return kiem_tra("Bài 1.2 - Lỗi tự định nghĩa", None, [])

    def ham_cham(o):
        try:
            return doc_khoang_cach(o)
        except Exception as loi:  # noqa: BLE001 - trả về tên loại lỗi để so
            return type(loi).__name__

    cases = [
        Case(args=("8.2",), expected=8.2, mo_ta='doc_khoang_cach("8.2")'),
        Case(args=("12.0",), expected=12.0, mo_ta='doc_khoang_cach("12.0") - đúng tầm tối đa'),
        Case(args=("0.1",), expected=0.1, mo_ta='doc_khoang_cach("0.1") - đúng tầm tối thiểu'),
        Case(args=("N/A",), expected="ValueError", mo_ta='doc_khoang_cach("N/A") - ô hỏng'),
        Case(args=("-3",), expected="LoiNgoaiTam", mo_ta='doc_khoang_cach("-3")'),
        Case(args=("15.5",), expected="LoiNgoaiTam", mo_ta='doc_khoang_cach("15.5")'),
    ]
    dat = kiem_tra("Bài 1.2 - Lỗi tự định nghĩa", ham_cham, cases)
    dat_lop = kiem_tra_gia_tri("Bài 1.2 - Class LoiNgoaiTam", [
        ("issubclass(LoiNgoaiTam, Exception)", issubclass(LoiNgoaiTam, Exception), True),
        ("LoiNgoaiTam.__name__", LoiNgoaiTam.__name__, "LoiNgoaiTam"),
    ])
    return dat and dat_lop


# --------------------------------------------------------------------------
# Bài 2: Đa hình và kết hợp
# --------------------------------------------------------------------------

def _dap_an_nguon():
    lidar = []
    with open(_duong_dan("khoang_cach_truoc.csv"), encoding="utf-8") as f:
        next(f)
        for dong in f:
            o = dong.strip().split(",")[1]
            if o != "" and float(o) != 0.0:
                lidar.append(float(o) / 100)
    with open(_duong_dan("obd.csv"), encoding="utf-8") as f:
        obd = [int(h["toc_do_kmh"]) for h in csv.DictReader(f)]
    with open(_duong_dan("gps.nmea"), encoding="utf-8") as f:
        gps = [int(d.split(",")[6]) for d in f if d.startswith("$GNGGA")]
    return lidar, obd, gps


def kiem_tra_2_1(NguonLidar, NguonObd, NguonGps) -> bool:
    """Ba lớp con của NguonDuLieu, mỗi lớp chỉ viết doc_dong(dong); NguonGps đặt BO_TIEU_DE = False."""
    lidar, obd, gps = _dap_an_nguon()
    cau_rmc = "$GNRMC,165940.00,A,2100.35986,N,10550.57994,E,21.60,0.0,081026,,,F*45\n"
    cau_gga = "$GNGGA,165940.00,2100.35986,N,10550.57994,E,5,16,0.8,12.6,M,-22.1,M,1.0,0000*45\n"

    def doc(L, ten_file):
        return L(L.__name__, _duong_dan(ten_file)).doc_file()

    def tom_tat(ds):
        return (len(ds), ds[:3]) if isinstance(ds, list) else ds

    return _cham_kich_ban("Bài 2.1 - Ba nguồn dữ liệu", (NguonLidar, NguonObd, NguonGps), [
        ("cả ba lớp kế thừa NguonDuLieu",
         lambda A, B, C: all(_co_lop_cha_ten(L, "NguonDuLieu") for L in (A, B, C)), True),
        ('NguonLidar.doc_dong("113.05,694.5\\n")', lambda A, B, C: A("x", "").doc_dong("113.05,694.5\n"), 6.945),
        ('NguonLidar.doc_dong("6.70,0.0\\n") - mất tín hiệu', lambda A, B, C: A("x", "").doc_dong("6.70,0.0\n"), None),
        ('NguonLidar.doc_dong("9.75,\\n") - ô trống', lambda A, B, C: A("x", "").doc_dong("9.75,\n"), None),
        ('NguonObd.doc_dong("113.00,29,1829,15.1\\n")', lambda A, B, C: B("x", "").doc_dong("113.00,29,1829,15.1\n"), 29),
        ("NguonGps.doc_dong(câu $GNGGA mã fix 5)", lambda A, B, C: C("x", "").doc_dong(cau_gga), 5),
        ("NguonGps.doc_dong(câu $GNRMC)", lambda A, B, C: C("x", "").doc_dong(cau_rmc), None),
        ("NguonGps.BO_TIEU_DE", lambda A, B, C: C.BO_TIEU_DE, False),
        ("NguonLidar.BO_TIEU_DE - dùng của lớp cha", lambda A, B, C: A.BO_TIEU_DE, True),
        ("NguonLidar(...).doc_file() -> (số giá trị, 3 giá trị đầu)",
         lambda A, B, C: tom_tat(doc(A, "khoang_cach_truoc.csv")), (len(lidar), lidar[:3])),
        ("NguonObd(...).doc_file() -> (số giá trị, 3 giá trị đầu)",
         lambda A, B, C: tom_tat(doc(B, "obd.csv")), (len(obd), obd[:3])),
        ("NguonGps(...).doc_file() -> (số giá trị, 3 giá trị đầu)",
         lambda A, B, C: tom_tat(doc(C, "gps.nmea")), (len(gps), gps[:3])),
    ])


def kiem_tra_2_2(so_mau_theo_nguon) -> bool:
    """so_mau_theo_nguon -> dict {ten nguồn: số giá trị doc_file() đọc được}."""
    lidar, obd, gps = _dap_an_nguon()
    return kiem_tra_gia_tri("Bài 2.2 - Đếm giá trị theo nguồn", [
        ("so_mau_theo_nguon", so_mau_theo_nguon, {"lidar": len(lidar), "obd": len(obd), "gps": len(gps)}),
    ])


def kiem_tra_2_3(XeDien) -> bool:
    """XeDien(XeVD)(bien_so, dung_luong_kwh, kwh_moi_km=0.15): self.pin là BoPin; di(km) -> True/False; muc_pin()."""

    def xe_moi(L):
        return L("30A-999", 60)

    def di_100(L):
        xe = xe_moi(L)
        return xe.di(100), xe.odo_km, xe.muc_pin()

    def di_100_roi_500(L):
        xe = xe_moi(L)
        xe.di(100)
        return xe.di(500), xe.odo_km, xe.muc_pin()

    def tieu_thu_rieng(L):
        xe = L("30A-888", 50, 0.2)
        return xe.di(50), xe.muc_pin()

    return _cham_kich_ban("Bài 2.3 - Xe điện có pin", (XeDien,), [
        ("XeDien kế thừa XeVD", lambda L: _co_lop_cha_ten(L, "XeVD"), True),
        ('XeDien("30A-999", 60): (bien_so, odo_km, muc_pin())',
         lambda L: (xe_moi(L).bien_so, xe_moi(L).odo_km, xe_moi(L).muc_pin()), ("30A-999", 0, 100.0)),
        ("xe.pin là một BoPin (kết hợp)", lambda L: type(xe_moi(L).pin).__name__, "BoPin"),
        ("di(100) -> (kết quả, odo_km, muc_pin())", di_100, (True, 100, 75.0)),
        ("di(100) rồi di(500) - không đủ pin", di_100_roi_500, (False, 100, 75.0)),
        ('XeDien("30A-888", 50, 0.2).di(50) -> (kết quả, muc_pin())', tieu_thu_rieng, (True, 80.0)),
    ])


# --------------------------------------------------------------------------
# Bài 3: Stack, Queue và deque
# --------------------------------------------------------------------------

def kiem_tra_3_1(ham) -> bool:
    """dao_nguoc_bang_stack(danh_sach) -> list đảo ngược, dùng nguyên lý LIFO (Stack)."""
    return kiem_tra(
        "Bài 3.1 - Đảo ngược bằng Stack",
        ham,
        [
            Case(args=([1, 2, 3],), expected=[3, 2, 1], mo_ta="dao_nguoc_bang_stack([1, 2, 3])"),
            Case(args=(["a"],), expected=["a"], mo_ta="1 phần tử"),
            Case(args=([],), expected=[], mo_ta="danh sách rỗng"),
        ],
    )


def kiem_tra_3_2(ham) -> bool:
    """dieu_huong_waypoint(danh_sach_toa_do) -> list thông báo theo đúng thứ tự FIFO (Queue).
    Mỗi thông báo có dạng: f"Dang di chuyen toi toa do {toa_do}"
    """
    return kiem_tra(
        "Bài 3.2 - Điều hướng Waypoint bằng Queue",
        ham,
        [
            Case(
                args=([(0, 0), (1, 2)],),
                expected=["Dang di chuyen toi toa do (0, 0)", "Dang di chuyen toi toa do (1, 2)"],
                mo_ta="dieu_huong_waypoint([(0, 0), (1, 2)])",
            ),
            Case(args=([],), expected=[], mo_ta="không có waypoint nào"),
        ],
    )


def kiem_tra_3_3(LichSuLenh) -> bool:
    """class LichSuLenh: thuc_hien(lenh), hoan_tac() -> lệnh vừa bỏ hoặc None, lenh_hien_tai(), __str__ nối bằng " -> "."""

    def ba_lenh(L):
        ls = L()
        for lenh in ("GIU_LAN", "DOI_LAN_TRAI", "TANG_TOC"):
            ls.thuc_hien(lenh)
        return ls

    def hoan_tac_hai_lan(L):
        ls = ba_lenh(L)
        return ls.hoan_tac(), ls.hoan_tac(), ls.lenh_hien_tai(), str(ls)

    def hoan_tac_qua_tay(L):
        ls = L()
        ls.thuc_hien("GIU_LAN")
        return ls.hoan_tac(), ls.hoan_tac(), ls.lenh_hien_tai()

    def hai_lich_su(L):
        a, b = L(), L()
        a.thuc_hien("GIU_LAN")
        return b.lenh_hien_tai()

    return _cham_kich_ban("Bài 3.3 - Lịch sử lệnh có hoàn tác", (LichSuLenh,), [
        ("thực hiện 3 lệnh: lenh_hien_tai()", lambda L: ba_lenh(L).lenh_hien_tai(), "TANG_TOC"),
        ("thực hiện 3 lệnh: str(ls)", lambda L: str(ba_lenh(L)), "GIU_LAN -> DOI_LAN_TRAI -> TANG_TOC"),
        ("hoàn tác 2 lần -> (lần 1, lần 2, lenh_hien_tai, str)", hoan_tac_hai_lan,
         ("TANG_TOC", "DOI_LAN_TRAI", "GIU_LAN", "GIU_LAN")),
        ("1 lệnh, hoàn tác 2 lần -> (lần 1, lần 2, lenh_hien_tai)", hoan_tac_qua_tay, ("GIU_LAN", None, None)),
        ("lịch sử rỗng: str(ls)", lambda L: str(L()), ""),
        ("hai lịch sử: thực hiện lệnh ở a, b vẫn rỗng", hai_lich_su, None),
    ])


def _dap_an_3_4():
    tho = loc = 0
    cua_so = deque(maxlen=5)
    with open(_duong_dan("khoang_cach_truoc.csv"), encoding="utf-8") as f:
        next(f)
        for dong in f:
            o = dong.strip().split(",")[1]
            if o == "":
                continue
            kc = float(o) / 100
            if kc <= 5.0:
                tho += 1
            cua_so.append(kc)
            if len(cua_so) == 5 and sum(cua_so) / 5 <= 5.0:
                loc += 1
    return tho, loc


def kiem_tra_3_4(canh_bao_tho, canh_bao_loc) -> bool:
    """canh_bao_tho, canh_bao_loc -> số mẫu cảnh báo trước và sau khi lọc trung bình 5 mẫu bằng deque(maxlen=5)."""
    tho, loc = _dap_an_3_4()
    return kiem_tra_gia_tri("Bài 3.4 - Lọc nhiễu LiDAR bằng cửa sổ trượt", [
        ("canh_bao_tho (khoang_cach_truoc.csv, mẫu <= 5.0 m)", canh_bao_tho, tho),
        ("canh_bao_loc (trung bình 5 mẫu gần nhất <= 5.0 m)", canh_bao_loc, loc),
    ])


# --------------------------------------------------------------------------
# Bài 4: Linked list
# --------------------------------------------------------------------------

def _chay_kich_ban_ll(TenLop, so_kich_ban):
    if so_kich_ban == 1:
        ds = TenLop()
        ds.them_cuoi("a")
        ds.them_cuoi("b")
        ds.them_cuoi("c")
        return ds.duyet()
    if so_kich_ban == 2:
        ds = TenLop()
        return ds.duyet()
    if so_kich_ban == 3:
        ds = TenLop()
        ds.them_cuoi(1)
        return ds.duyet()
    raise ValueError(f"kịch bản không hợp lệ: {so_kich_ban}")


def kiem_tra_4_1(TenLop) -> bool:
    """class DanhSachLienKet (dùng Node đã có sẵn ở ô ví dụ).
    __init__(self) -> self.head = None
    them_cuoi(self, data) -> nối Node mới vào cuối danh sách
    duyet(self) -> list chứa data của mọi Node theo đúng thứ tự
    """
    ham = (lambda so: _chay_kich_ban_ll(TenLop, so)) if isinstance(TenLop, type) else None
    return kiem_tra(
        "Bài 4.1 - Danh sách liên kết đơn",
        ham,
        [
            Case(args=(1,), expected=["a", "b", "c"], mo_ta="thêm 3 phần tử vào cuối"),
            Case(args=(2,), expected=[], mo_ta="danh sách rỗng"),
            Case(args=(3,), expected=[1], mo_ta="chỉ 1 phần tử"),
        ],
    )


def kiem_tra_4_2(LoTrinh) -> bool:
    """class LoTrinh(DanhSachLienKet) thêm them_dau(data), do_dai(), __str__ nối data bằng " -> "."""

    def lo_trinh(L):
        lt = L()
        lt.them_cuoi("WP1")
        lt.them_cuoi("WP2")
        lt.them_dau("XUAT_PHAT")
        return lt

    def them_dau_rong(L):
        lt = L()
        lt.them_dau("WP1")
        lt.them_cuoi("WP2")
        return lt.duyet()

    return _cham_kich_ban("Bài 4.2 - Lộ trình waypoint bằng danh sách liên kết", (LoTrinh,), [
        ("LoTrinh kế thừa DanhSachLienKet", lambda L: _co_lop_cha_ten(L, "DanhSachLienKet"), True),
        ("WP1, WP2 rồi them_dau(XUAT_PHAT): duyet()", lambda L: lo_trinh(L).duyet(), ["XUAT_PHAT", "WP1", "WP2"]),
        ("cùng lộ trình: do_dai()", lambda L: lo_trinh(L).do_dai(), 3),
        ("cùng lộ trình: str(lt)", lambda L: str(lo_trinh(L)), "XUAT_PHAT -> WP1 -> WP2"),
        ("them_dau vào lộ trình rỗng rồi them_cuoi", them_dau_rong, ["WP1", "WP2"]),
        ("lộ trình rỗng: do_dai()", lambda L: L().do_dai(), 0),
        ("lộ trình rỗng: str(lt)", lambda L: str(L()), ""),
    ])


# --------------------------------------------------------------------------
# Dự án tuần 4 - Polygon Area Calculator (giữ nguyên kịch bản của khoá cũ)
# --------------------------------------------------------------------------

def _chay_kich_ban_hinh(HinhChuNhat, HinhVuong, so_kich_ban):
    if so_kich_ban == 1:
        hcn = HinhChuNhat(5, 3)
        return (hcn.dien_tich(), hcn.chu_vi())
    if so_kich_ban == 2:
        hv = HinhVuong(4)
        return (hv.dien_tich(), hv.chu_vi())
    if so_kich_ban == 3:
        hv = HinhVuong(4)
        hv.dat_canh(6)
        return (hv.dien_tich(), hv.chieu_dai, hv.chieu_rong)
    if so_kich_ban == 4:
        hv = HinhVuong(2)
        return isinstance(hv, HinhChuNhat)
    raise ValueError(f"kịch bản không hợp lệ: {so_kich_ban}")


def kiem_tra_du_an(HinhChuNhat, HinhVuong) -> bool:
    """2 class: HinhChuNhat (lớp cha) và HinhVuong (kế thừa HinhChuNhat).
    HinhChuNhat.__init__(self, chieu_dai, chieu_rong)
    HinhChuNhat.dien_tich(self); HinhChuNhat.chu_vi(self)
    HinhVuong.__init__(self, canh) -> gọi super().__init__(canh, canh)
    HinhVuong.dat_canh(self, canh_moi) -> đổi CẢ chieu_dai và chieu_rong để luôn bằng nhau
    """
    ham = ((lambda so: _chay_kich_ban_hinh(HinhChuNhat, HinhVuong, so))
           if isinstance(HinhChuNhat, type) and isinstance(HinhVuong, type) else None)
    return kiem_tra(
        "Dự án tuần 4 - Máy tính diện tích đa giác",
        ham,
        [
            Case(args=(1,), expected=(15, 16), mo_ta="hình chữ nhật 5x3"),
            Case(args=(2,), expected=(16, 16), mo_ta="hình vuông cạnh 4"),
            Case(args=(3,), expected=(36, 6, 6), mo_ta="đổi cạnh -> cả 2 chiều phải bằng nhau"),
            Case(args=(4,), expected=True, mo_ta="HinhVuong phải là một HinhChuNhat"),
        ],
    )
