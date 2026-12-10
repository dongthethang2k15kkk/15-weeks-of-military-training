# ---
# jupyter:
#   jupytext:
#     text_representation:
#       extension: .py
#       format_name: percent
#   kernelspec:
#     display_name: Python 3
#     language: python
#     name: python3
# ---

# %% [markdown]
# [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/dongthethang2k15kkk/15-weeks-of-military-training/blob/main/week7/week_7.ipynb)
#
# # Tuần 7 — Bài kiểm tra phần Python
#
# Bài kiểm tra gồm 15 câu, làm trong **60 phút**, nội dung trải đều sáu tuần đã học.
#
# | Phần | Nội dung | Số câu | Thời gian gợi ý |
# |---|---|---|---|
# | Phần 1 | Đọc code, chọn đáp án đúng | 12 | 30 phút |
# | Phần 2 | Sửa hai hàm có lỗi, viết một hàm | 3 | 30 phút |
#
# Điểm là số câu đúng. Ô cuối notebook in điểm của bạn.
#
# **Quy tắc:** không sửa nội dung các ô kiểm tra và ô nộp bài. Phần 1 chỉ đọc, không chép code ra ô để chạy.

# %%
# Ô thiết lập - chạy đầu tiên, mỗi lần mở notebook.
import os
import sys
import urllib.request

REPO_RAW = "https://raw.githubusercontent.com/dongthethang2k15kkk/15-weeks-of-military-training/main"

# File của tuần này. Trên Colab luôn tải lại file bộ chấm, vì bản cũ của tuần trước có thể còn trong máy ảo.
FILE_TESTS = ("runner.py", "test_week7.py")
FILE_DATA = ()

# Mở notebook từ thư mục week7/ trên máy: lùi ra thư mục gốc, nơi có sẵn tests/.
if not os.path.isdir("tests") and os.path.isdir(os.path.join("..", "tests")):
    os.chdir("..")

trong_colab = "google.colab" in sys.modules
for thu_muc, danh_sach in (("tests", FILE_TESTS), ("data", FILE_DATA)):
    os.makedirs(thu_muc, exist_ok=True)
    for ten_file in danh_sach:
        duong_dan = os.path.join(thu_muc, ten_file)
        if not os.path.isfile(duong_dan) or (trong_colab and thu_muc == "tests"):
            urllib.request.urlretrieve(f"{REPO_RAW}/{thu_muc}/{ten_file}", duong_dan)
open(os.path.join("tests", "__init__.py"), "a").close()

if os.getcwd() not in sys.path:
    sys.path.insert(0, os.getcwd())

from tests.test_week7 import (
    kiem_tra_13,
    kiem_tra_14,
    kiem_tra_15,
    nop_bai,
    thu,
)

print("Moi truong san sang. Phien ban Python:", sys.version.split()[0])

# %% [markdown]
# ---
# ## Phần 1 — Đọc code (12 câu, khoảng 30 phút)
#
# Mỗi câu có một đoạn code và bốn đáp án. Đọc code, lần theo từng dòng bằng tay, rồi chọn đáp án ở ô
# ngay dưới câu hỏi. Trên Colab, dòng `cau_...` có một ô chọn ở bên phải ô code: bấm vào và chọn `A`,
# `B`, `C` hoặc `D`, Colab tự ghi lựa chọn vào code. Mở bằng công cụ khác thì sửa thẳng chuỗi trong
# dấu nháy thành một trong bốn chữ đó.
#
# Phần này không có ô kiểm tra riêng. Ô nộp bài ở cuối notebook đếm số câu đúng.

# %% [markdown]
# ### Câu 1
#
# ```python
# khoang_cach = [12.5, 0.0, 3.2, 8.0, 0.0, 15.1]
# dem = 0
# for d in khoang_cach:
#     if d == 0.0:
#         continue
#     if d < 10:
#         dem += 1
# print(dem)
# ```
#
# Đoạn code in ra gì?
#
# | | |
# |---|---|
# | A | `4` |
# | B | `2` |
# | C | `3` |
# | D | `6` |

# %%
cau_1 = "chua chon"  # @param ["chua chon", "A", "B", "C", "D"]

# %% [markdown]
# ### Câu 2
#
# ```python
# toc_do = [40, 42, 45, 50, 48, 44]
# print(toc_do[1:4], toc_do[-2:])
# ```
#
# Đoạn code in ra gì?
#
# | | |
# |---|---|
# | A | `[40, 42, 45, 50] [48, 44]` |
# | B | `[42, 45, 50, 48] [44]` |
# | C | `[42, 45, 50] [44, 48]` |
# | D | `[42, 45, 50] [48, 44]` |

# %%
cau_2 = "chua chon"  # @param ["chua chon", "A", "B", "C", "D"]

# %% [markdown]
# ### Câu 3
#
# ```python
# def ghi_canh_bao(thong_bao, nhat_ky=[]):
#     nhat_ky.append(thong_bao)
#     return nhat_ky
#
# a = ghi_canh_bao("pin yeu")
# b = ghi_canh_bao("qua toc do")
# print(len(a), len(b))
# ```
#
# Đoạn code in ra gì?
#
# | | |
# |---|---|
# | A | `1 1` |
# | B | `1 2` |
# | C | `2 2` |
# | D | báo lỗi `TypeError` |

# %%
cau_3 = "chua chon"  # @param ["chua chon", "A", "B", "C", "D"]

# %% [markdown]
# ### Câu 4
#
# ```python
# cac_o = ["12", "", "7.5", "N/A", "3"]
# tong = 0
# so_loi = 0
# for o in cac_o:
#     try:
#         tong += float(o)
#     except ValueError:
#         so_loi += 1
# print(tong, so_loi)
# ```
#
# Đoạn code in ra gì?
#
# | | |
# |---|---|
# | A | `22.5 2` |
# | B | `22.5 1` |
# | C | `15.0 2` |
# | D | chương trình dừng ở `float("")` vì `ValueError` |

# %%
cau_4 = "chua chon"  # @param ["chua chon", "A", "B", "C", "D"]

# %% [markdown]
# ### Câu 5
#
# ```python
# class Pin:
#     def __init__(self, muc):
#         self.muc = muc
#
#     def tieu_hao(self, phan_tram):
#         self.muc = max(0, self.muc - phan_tram)
#
# p1 = Pin(30)
# p2 = p1
# p2.tieu_hao(50)
# print(p1.muc, p2.muc)
# ```
#
# Đoạn code in ra gì?
#
# | | |
# |---|---|
# | A | `30 0` |
# | B | `0 0` |
# | C | `30 -20` |
# | D | `-20 -20` |

# %%
cau_5 = "chua chon"  # @param ["chua chon", "A", "B", "C", "D"]

# %% [markdown]
# ### Câu 6
#
# ```python
# class CamBien:
#     def __init__(self, ten):
#         self.ten = ten
#
#     def mo_ta(self):
#         return "cam bien " + self.ten
#
# class Lidar(CamBien):
#     def mo_ta(self):
#         return "lidar, " + super().mo_ta()
#
# for cb in [CamBien("gps"), Lidar("truoc")]:
#     print(cb.mo_ta())
# ```
#
# Đoạn code in ra hai dòng nào?
#
# | | |
# |---|---|
# | A | `cam bien gps` rồi `cam bien truoc` |
# | B | báo lỗi `AttributeError` vì `Lidar` không có `__init__` |
# | C | `lidar, cam bien gps` rồi `lidar, cam bien truoc` |
# | D | `cam bien gps` rồi `lidar, cam bien truoc` |

# %%
cau_6 = "chua chon"  # @param ["chua chon", "A", "B", "C", "D"]

# %% [markdown]
# ### Câu 7
#
# ```python
# from collections import deque
#
# hang_doi = deque()
# ngan_xep = []
# for x in [1, 2, 3]:
#     hang_doi.append(x)
#     ngan_xep.append(x)
# print(hang_doi.popleft(), ngan_xep.pop())
# ```
#
# Đoạn code in ra gì?
#
# | | |
# |---|---|
# | A | `1 1` |
# | B | `3 3` |
# | C | `1 3` |
# | D | `3 1` |

# %%
cau_7 = "chua chon"  # @param ["chua chon", "A", "B", "C", "D"]

# %% [markdown]
# ### Câu 8
#
# ```python
# def dem(ds):
#     if len(ds) == 0:
#         return 0
#     if ds[0] < 5:
#         return 1 + dem(ds[1:])
#     return dem(ds[1:])
#
# print(dem([3, 8, 1, 5, 4]))
# ```
#
# Đoạn code in ra gì?
#
# | | |
# |---|---|
# | A | `2` |
# | B | `4` |
# | C | `5` |
# | D | `3` |

# %%
cau_8 = "chua chon"  # @param ["chua chon", "A", "B", "C", "D"]

# %% [markdown]
# ### Câu 9
#
# ```python
# def tim(ds, x):
#     trai, phai = 0, len(ds) - 1
#     buoc = 0
#     while trai <= phai:
#         giua = (trai + phai) // 2
#         buoc += 1
#         if ds[giua] == x:
#             return buoc
#         if ds[giua] < x:
#             trai = giua + 1
#         else:
#             phai = giua - 1
#     return -1
#
# print(tim([2, 5, 8, 12, 16, 23, 38, 56, 72, 91], 23))
# ```
#
# Đoạn code in ra gì?
#
# | | |
# |---|---|
# | A | `3` |
# | B | `2` |
# | C | `4` |
# | D | `6` |

# %%
cau_9 = "chua chon"  # @param ["chua chon", "A", "B", "C", "D"]

# %% [markdown]
# ### Câu 10
#
# Chèn lần lượt các số `7, 3, 9, 1, 5, 8` vào một cây tìm kiếm nhị phân đang rỗng: số nhỏ hơn nút
# đang xét thì đi sang trái, còn lại đi sang phải. Sau đó gọi hàm dưới đây với gốc của cây.
#
# ```python
# def dem_la(goc):
#     if goc is None:
#         return 0
#     if goc.trai is None and goc.phai is None:
#         return 1
#     return dem_la(goc.trai) + dem_la(goc.phai)
# ```
#
# `dem_la(goc)` trả về bao nhiêu?
#
# | | |
# |---|---|
# | A | `2` |
# | B | `3` |
# | C | `4` |
# | D | `6` |

# %%
cau_10 = "chua chon"  # @param ["chua chon", "A", "B", "C", "D"]

# %% [markdown]
# ### Câu 11
#
# ```python
# do_thi = {
#     "A": ["B", "C"],
#     "B": ["D"],
#     "C": ["D", "E"],
#     "D": [],
#     "E": [],
# }
# thu_tu = []
#
# def dfs(dinh, da_tham):
#     da_tham.add(dinh)
#     thu_tu.append(dinh)
#     for ke in do_thi[dinh]:
#         if ke not in da_tham:
#             dfs(ke, da_tham)
#
# dfs("A", set())
# print(thu_tu)
# ```
#
# Đoạn code in ra gì?
#
# | | |
# |---|---|
# | A | `['A', 'B', 'C', 'D', 'E']` |
# | B | `['A', 'B', 'D', 'C', 'D', 'E']` |
# | C | `['A', 'B', 'D', 'C', 'E']` |
# | D | `['A', 'C', 'E', 'D', 'B']` |

# %%
cau_11 = "chua chon"  # @param ["chua chon", "A", "B", "C", "D"]

# %% [markdown]
# ### Câu 12
#
# ```python
# def fib(n, cache):
#     if n in cache:
#         return cache[n]
#     if n <= 1:
#         return n
#     cache[n] = fib(n - 1, cache) + fib(n - 2, cache)
#     return cache[n]
#
# cache = {}
# fib(6, cache)
# print(len(cache), cache[6])
# ```
#
# Đoạn code in ra gì?
#
# | | |
# |---|---|
# | A | `7 8` |
# | B | `5 13` |
# | C | `6 8` |
# | D | `5 8` |

# %%
cau_12 = "chua chon"  # @param ["chua chon", "A", "B", "C", "D"]

# %% [markdown]
# ---
# ## Phần 2 — Sửa lỗi và viết hàm (3 câu, khoảng 30 phút)
#
# Mỗi câu có một ô code và một ô kiểm tra ngay dưới. Ô kiểm tra chỉ báo **Đạt** hoặc **Chưa đạt**, không
# in kết quả mong đợi. Dùng bảng ví dụ trong đề và các dòng `thu(...)` để tự kiểm tra trước.
#
# Với hai câu 🐞, cuối ô code có sẵn vài dòng `thu(ten_ham, tham_so, ...)`. Mỗi dòng gọi hàm một lần và in
# kết quả, hàm báo lỗi thì in tên lỗi. Bạn thêm dòng `thu(...)` khác tuỳ ý. Sửa xong ô code phải chạy lại
# chính ô đó rồi mới chạy ô kiểm tra.

# %% [markdown]
# ### 🐞 Câu 13 — Sửa hàm tìm giây phanh gấp
#
# Thời lượng: khoảng 10 phút.
#
# **Đầu vào:** `toc_do` là list tốc độ (km/h) đo mỗi giây một lần, `nguong` là một số. Hai tham số do bộ
# chấm truyền vào, bạn không tự khai báo dữ liệu.
#
# **Bạn viết:** sửa hàm `giay_phanh_gap(toc_do, nguong)` trong ô dưới. Hàm chạy được nhưng sai ở vài
# trường hợp. Có hai chỗ sai.
#
# **Đầu ra:** list các chỉ số `i` mà tốc độ giảm ít nhất `nguong` so với giây ngay trước đó, tức là
# `toc_do[i - 1] - toc_do[i] >= nguong`, theo thứ tự tăng dần. Giây đầu tiên không có giây trước nên không
# bao giờ nằm trong kết quả.
#
# **Ví dụ:**
#
# | Lời gọi | Kết quả đúng | Vì sao |
# |---|---|---|
# | `giay_phanh_gap([50, 48, 40, 41, 30], 8)` | `[2, 4]` | giảm 8 ở chỉ số 2, giảm 11 ở chỉ số 4 |
# | `giay_phanh_gap([10, 30, 32], 15)` | `[]` | tốc độ chỉ tăng |
#
# **Bộ chấm:** gọi `giay_phanh_gap` với các list khác, kể cả list rỗng.

# %%
def giay_phanh_gap(toc_do, nguong):
    ket_qua = []
    for i in range(len(toc_do)):
        if toc_do[i - 1] - toc_do[i] > nguong:
            ket_qua.append(i)
    return ket_qua


thu(giay_phanh_gap, [50, 48, 40, 41, 30], 8)
thu(giay_phanh_gap, [10, 30, 32], 15)

# %%
kiem_tra_13(giay_phanh_gap)

# %% [markdown]
# ### 🐞 Câu 14 — Sửa hàm đếm giá trị trong khoảng trên cây BST
#
# Thời lượng: khoảng 10 phút.
#
# **Đầu vào:** `goc` là gốc một cây tìm kiếm nhị phân (`None` nếu cây rỗng), dựng bằng class `NutBST` và
# hàm `chen_bst` cho sẵn trong ô. `thap` và `cao` là hai số, `thap <= cao`. Bộ chấm tự dựng cây và truyền
# vào, bạn không tự khai báo dữ liệu.
#
# **Bạn viết:** sửa hàm `dem_trong_khoang(goc, thap, cao)` ở dưới mốc "Chỗ bạn viết". Có hai chỗ sai.
#
# **Đầu ra:** số giá trị trong cây nằm trong đoạn từ `thap` đến `cao`, tính cả hai đầu mút.
#
# **Ví dụ:** cây dựng từ `[50, 30, 70, 20, 40, 60, 80]`:
#
# ```
#          50
#        /    \
#      30      70
#     /  \    /  \
#    20  40  60  80
# ```
#
# | Lời gọi | Kết quả đúng | Vì sao |
# |---|---|---|
# | `dem_trong_khoang(goc, 30, 60)` | `4` | 30, 40, 50, 60 |
# | `dem_trong_khoang(goc, 65, 100)` | `2` | 70, 80 |
# | `dem_trong_khoang(None, 1, 5)` | `0` | cây rỗng |
#
# **Bộ chấm:** dựng vài cây khác và gọi `dem_trong_khoang` với nhiều khoảng.

# %%
# ---------- Dữ liệu cho sẵn, không sửa ----------
class NutBST:
    def __init__(self, gia_tri):
        self.gia_tri = gia_tri
        self.trai = None
        self.phai = None


def chen_bst(goc, gia_tri):
    if goc is None:
        return NutBST(gia_tri)
    if gia_tri < goc.gia_tri:
        goc.trai = chen_bst(goc.trai, gia_tri)
    else:
        goc.phai = chen_bst(goc.phai, gia_tri)
    return goc


goc_vi_du = None
for x in [50, 30, 70, 20, 40, 60, 80]:
    goc_vi_du = chen_bst(goc_vi_du, x)

# ---------- Chỗ bạn viết ----------
def dem_trong_khoang(goc, thap, cao):
    if goc is None:
        return 0
    dem = 0
    if thap < goc.gia_tri < cao:
        dem = 1
    return dem + dem_trong_khoang(goc.trai, thap, cao)


thu(dem_trong_khoang, goc_vi_du, 30, 60)
thu(dem_trong_khoang, goc_vi_du, 65, 100)
thu(dem_trong_khoang, None, 1, 5)

# %%
kiem_tra_14(dem_trong_khoang)

# %% [markdown]
# ### 🎯 Câu 15 — Đếm mã lỗi theo nhóm
#
# Thời lượng: khoảng 10 phút.
#
# Mã lỗi OBD-II có chữ cái đầu cho biết nhóm: `P` là động cơ và hộp số, `C` là khung gầm, `B` là thân
# xe, `U` là mạng giao tiếp giữa các ECU.
#
# **Đầu vào:** `cac_ma` là list các chuỗi mã lỗi, có thể có chuỗi rỗng `""`. Bộ chấm truyền vào, bạn không
# tự khai báo dữ liệu.
#
# **Bạn viết:** hàm `dem_theo_nhom(cac_ma)` thay cho dòng `pass`.
#
# **Đầu ra:** dict, khoá là chữ cái đầu của mã, giá trị là số mã thuộc nhóm đó. Bỏ qua chuỗi rỗng. Nhóm
# không có mã nào thì không có trong dict.
#
# **Ví dụ:**
#
# | Lời gọi | Kết quả đúng |
# |---|---|
# | `dem_theo_nhom(["P0301", "U0100", "P0420", "C0035"])` | `{"P": 2, "U": 1, "C": 1}` |
# | `dem_theo_nhom(["B1000", "", "B1000"])` | `{"B": 2}` |
# | `dem_theo_nhom([])` | `{}` |
#
# **Bộ chấm:** gọi `dem_theo_nhom` với các list khác. Thứ tự khoá trong dict không quan trọng.

# %%
def dem_theo_nhom(cac_ma):
    # TODO
    pass


thu(dem_theo_nhom, ["P0301", "U0100", "P0420", "C0035"])
thu(dem_theo_nhom, ["B1000", "", "B1000"])
thu(dem_theo_nhom, [])

# %%
kiem_tra_15(dem_theo_nhom)

# %% [markdown]
# ---
# ## Nộp bài
#
# Chạy ô dưới để xem điểm. Ô này đọc lại đáp án Phần 1 và chấm lại ba hàm ở Phần 2, nên hãy chạy lại các
# ô đã sửa trước khi chạy ô này.

# %%
dap_an_phan_1 = {
    1: cau_1, 2: cau_2, 3: cau_3, 4: cau_4, 5: cau_5, 6: cau_6,
    7: cau_7, 8: cau_8, 9: cau_9, 10: cau_10, 11: cau_11, 12: cau_12,
}

diem = nop_bai(dap_an_phan_1, giay_phanh_gap, dem_trong_khoang, dem_theo_nhom)

# %% [markdown]
# ### Lưu bài và nộp bài
#
# Bản mở từ link là bản của repo, không lưu được bài làm. Vào `File > Save a copy in Drive` ngay từ đầu
# rồi làm trên bản trong Drive.
#
# Để nộp bài:
#
# 1. Dùng repo bạn đã tạo từ template (chưa có thì tạo tại
#    https://github.com/dongthethang2k15kkk/15-weeks-of-military-training/generate, nên chọn Private).
# 2. Ở bản trong Drive, vào `File > Save a copy in GitHub`, chọn repo của bạn, đường dẫn
#    `week7/week_7.ipynb`, ghi commit message dạng `week7: nop bai kiem tra`.
# 3. Mở tab Actions của repo, bấm vào lần chạy mới nhất để xem điểm.
