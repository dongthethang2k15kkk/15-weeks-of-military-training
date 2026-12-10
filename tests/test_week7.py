"""Bộ chấm tuần 7 - bài kiểm tra phần Python.

  - Phần 1 (câu 1-12): trắc nghiệm, đáp án lưu dạng băm. Chỉ ô nộp bài chấm, và chỉ in tổng số câu đúng.
  - Phần 2 (câu 13-15): gọi hàm học viên với nhiều đầu vào, so mã băm của kết quả. Chỉ in Đạt / Chưa đạt.
  - Không bao giờ ném lỗi, kể cả khi AUTOGRADE=1: điểm là số câu đúng, không có đạt/trượt.
"""

from __future__ import annotations

import hashlib

try:
    from .runner import RESET, VANG, XANH, thu  # noqa: F401 - thu cho notebook import
except ImportError:  # khi chạy trực tiếp trong Colab, không qua package
    from runner import RESET, VANG, XANH, thu  # noqa: F401


# --------------------------------------------------------------------------
# Mã băm
# --------------------------------------------------------------------------

def _bam_cau(so_cau, chu):
    return hashlib.sha256(f"tuan7_cau_{so_cau}:{str(chu).strip().upper()}".encode()).hexdigest()


def _chuan(x):
    """Đưa kết quả về một dạng cố định: 4.0 coi như 4, dict không phụ thuộc thứ tự khoá."""
    if isinstance(x, bool):
        return x
    if isinstance(x, float) and x.is_integer():
        return int(x)
    if isinstance(x, dict):
        return ("dict", sorted((repr(_chuan(k)), repr(_chuan(v))) for k, v in x.items()))
    if isinstance(x, (list, tuple)):
        return [_chuan(v) for v in x]
    return x


def _bam(x):
    return hashlib.sha256(("tuan7:" + repr(_chuan(x))).encode()).hexdigest()


_MA_DAP_AN = {
    1: "e607b9bb3a341efac227f4c2b914bee0bbb766f055a9df9427b69326f82625a8",
    2: "468e95c0d829b0b37896063e6c1c259b262a339c27b67d66a019d29c2c8e5040",
    3: "e6ff944d73442d0f0d490a3f47c7dbba543ac3f305e62b6941c003070fb9cc2d",
    4: "4a0e48116c24c313bb15baa1cd84eba4828338e0a570750ce7917da954b8e8e5",
    5: "ee95b3260bcc600f036622bb45cffde4c5474931658d82693b4a54edc1660be4",
    6: "31a1ad65cc7ded998910d004295631a80b37bc8a40cbb5a7c18d70b3f414ad31",
    7: "36c0160fa8fb8fbd26ab3f3827b89e3bb09c20c60e598efeb5f08e8ec3441d6f",
    8: "aea8b66769c5ac23be902bb1bb975685099b1a396c9375080b11c64efb38c736",
    9: "7a7889a42325357646df9006e4a2449b4405eced1e4f9f7722034b36a2f3d722",
    10: "35cfd5e7712076db51a589acfa73790deebf437c99e6b4c5919c9cdb562e8013",
    11: "e3f17ee6ea4300b6510560af3275895a47b5fcad9d2334b07f294a285510f944",
    12: "7a023a3d30445a8fbd6aa1129d481600de287fab432e268617b883616b393b95",
}


# --------------------------------------------------------------------------
# Cây dùng để chấm câu 14 (độc lập với class của học viên)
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


_CAY_1 = [50, 30, 70, 20, 40, 60, 80]
_CAY_2 = [8, 3, 10, 1, 6, 14, 4, 7, 13]


# --------------------------------------------------------------------------
# Các lời gọi của Phần 2: (mô tả, hàm nhận hàm học viên rồi gọi nó, mã băm kết quả đúng)
# Dữ liệu dựng mới cho mỗi lần gọi, hàm học viên có sửa list hay cây cũng không ảnh hưởng lần sau.
# --------------------------------------------------------------------------

_CAC_CASE = {
    "13": [
        ("ví dụ 1", lambda f: f([50, 48, 40, 41, 30], 8), "7f4b465a4d5fd77301b75f5dc16a766cb9d09d103e52918c76f58b3851e5727f"),
        ("ví dụ 2", lambda f: f([10, 30, 32], 15), "96c30c50ea43271931ebfd218626491dbd246a7c1e952e61008f0bfc260470d5"),
        ("giảm đúng bằng ngưỡng", lambda f: f([60, 52], 8), "fa10341d14862ffedccf5dd25826086fad2e3fde7c451348aa879f1ab54a06a5"),
        ("list rỗng", lambda f: f([], 5), "96c30c50ea43271931ebfd218626491dbd246a7c1e952e61008f0bfc260470d5"),
        ("một phần tử", lambda f: f([45], 5), "96c30c50ea43271931ebfd218626491dbd246a7c1e952e61008f0bfc260470d5"),
        ("nhiều lần phanh", lambda f: f([80, 70, 70, 55, 56, 40, 30], 10), "89a6d051693a55263a0bd24a47a5d326f955a54e6c45d4819842ae5455ed4916"),
        ("giây đầu tiên", lambda f: f([5, 40, 38], 30), "96c30c50ea43271931ebfd218626491dbd246a7c1e952e61008f0bfc260470d5"),
    ],
    "14": [
        ("ví dụ 1", lambda f: f(_xay(_CAY_1), 30, 60), "314368ca592d7285b6876a37cd8271b03310241e0e91c4ad73cfa4d68691a7ff"),
        ("ví dụ 2", lambda f: f(_xay(_CAY_1), 65, 100), "2cc7c96420af19dda7e77bb5a42e791dc7092e86d57b6741eb7ad83f33a1d962"),
        ("cây rỗng", lambda f: f(None, 1, 5), "3b71f2fe9cfc52cea628af516055cf956ee0b949d1dc0d300748d485d7357328"),
        ("không giá trị nào", lambda f: f(_xay(_CAY_1), 0, 10), "3b71f2fe9cfc52cea628af516055cf956ee0b949d1dc0d300748d485d7357328"),
        ("đầu mút là lá phải cùng", lambda f: f(_xay(_CAY_1), 80, 80), "17bb138a553783729c515e87dc2decdb227b9aa7c88bfcc5db93ec7cd1108f86"),
        ("cây một nút", lambda f: f(_xay([5]), 5, 5), "17bb138a553783729c515e87dc2decdb227b9aa7c88bfcc5db93ec7cd1108f86"),
        ("cây lệch", lambda f: f(_xay(_CAY_2), 4, 13), "7983340f64cfe25186aa5533658ea7b2af41b6b5ff117224c43995bf2387d851"),
        ("cả cây", lambda f: f(_xay(_CAY_2), 1, 14), "8c0fc44e3dabad9159fea667068008386d9672dd5122fce1fa4e2bea411b4bd7"),
    ],
    "15": [
        ("ví dụ 1", lambda f: f(["P0301", "U0100", "P0420", "C0035"]), "c86512e6b55a4398a01a09fef32bb93f8f5a83a97c3fe815d3faeba4691c8133"),
        ("ví dụ 2", lambda f: f(["B1000", "", "B1000"]), "b634ddf5237335d6ee845c99ad39a9aab44d6ce609692e3c1cf263c960aa5347"),
        ("list rỗng", lambda f: f([]), "3f6d5f0584667d47803eb3bb587f64547a3156e7b3712f9b053974eeab98667e"),
        ("chỉ có chuỗi rỗng", lambda f: f(["", ""]), "3f6d5f0584667d47803eb3bb587f64547a3156e7b3712f9b053974eeab98667e"),
        ("nhiều nhóm", lambda f: f(["U0100", "U0101", "U0102", "P0300"]), "9073915629393506dbdca1a894532205a09077fb85eb779ecd75a8929a737baf"),
        ("một mã", lambda f: f(["C0035"]), "50c933d058dd2f0c152a46c92a0d43e12f0abbc429f723abdde87ead96a1324e"),
    ],
}


# --------------------------------------------------------------------------
# Chấm
# --------------------------------------------------------------------------

def _dem_trac_nghiem(dap_an):
    if not isinstance(dap_an, dict):
        return 0
    return sum(1 for so, ma in _MA_DAP_AN.items() if _bam_cau(so, dap_an.get(so, "")) == ma)


def _dat(so_cau, ham):
    """True nếu hàm cho kết quả đúng ở mọi lời gọi. Không in gì, không ném lỗi."""
    if not callable(ham):
        return False
    for _, goi, ma in _CAC_CASE[so_cau]:
        try:
            if _bam(goi(ham)) != ma:
                return False
        except Exception:  # noqa: BLE001 - hàm học viên lỗi thì tính là chưa đạt
            return False
    return True


def _in_ket_qua(so_cau, dat):
    if dat:
        print(f"Câu {so_cau}: {XANH}Đạt{RESET}")
    else:
        print(f"Câu {so_cau}: {VANG}Chưa đạt{RESET}")
    return dat


def kiem_tra_13(giay_phanh_gap):
    return _in_ket_qua("13", _dat("13", giay_phanh_gap))


def kiem_tra_14(dem_trong_khoang):
    return _in_ket_qua("14", _dat("14", dem_trong_khoang))


def kiem_tra_15(dem_theo_nhom):
    return _in_ket_qua("15", _dat("15", dem_theo_nhom))


def nop_bai(dap_an_phan_1, giay_phanh_gap, dem_trong_khoang, dem_theo_nhom):
    """In điểm từng phần và tổng. Trả về số câu đúng (0 đến 15)."""
    dung_1 = _dem_trac_nghiem(dap_an_phan_1)
    chua_chon = 0
    if isinstance(dap_an_phan_1, dict):
        chua_chon = sum(1 for so in _MA_DAP_AN
                        if str(dap_an_phan_1.get(so, "")).strip().upper() not in ("A", "B", "C", "D"))
    print(f"Phần 1 - Đọc code: {dung_1}/12 câu đúng")
    if chua_chon:
        print(f"  (còn {chua_chon} câu chưa chọn đáp án)")

    print("Phần 2 - Sửa lỗi và viết hàm:")
    dung_2 = 0
    for so_cau, ham in (("13", giay_phanh_gap), ("14", dem_trong_khoang), ("15", dem_theo_nhom)):
        print("  ", end="")
        dung_2 += _in_ket_qua(so_cau, _dat(so_cau, ham))

    tong = dung_1 + dung_2
    print(f"\nTONG KET TUAN 7: {tong}/15 cau dung")
    return tong
