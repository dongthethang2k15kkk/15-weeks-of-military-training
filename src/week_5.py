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
# [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/dongthethang2k15kkk/15-weeks-of-military-training/blob/main/week5/week_5.ipynb)
#
# # Tuần 5 — Thuật toán cốt lõi & Bảng băm
#
# **Mục tiêu sau tuần này, bạn phải làm được:**
#
# 1. Nhìn một đoạn code và nói được nó chạy `O(1)`, `O(log n)`, `O(n)` hay `O(n²)`.
# 2. Lần theo một hàm đệ quy bằng tay: hàm được gọi với tham số nào, trả về gì, theo thứ tự nào.
# 3. Đọc, tìm lỗi và sửa được Merge Sort, tìm kiếm nhị phân, bảng băm.
# 4. Tự nghĩ ra đầu vào để thử một hàm: list rỗng, một phần tử, giá trị bằng ngưỡng, phần tử đầu và cuối.
# 5. Đọc hiểu `lambda`, `*args`, `**kwargs` khi gặp trong code.
#
# **Quy tắc:** không sửa nội dung các ô kiểm tra. Chỉ viết code vào chỗ có `# TODO`
# hoặc chỗ được đánh dấu là chỗ viết của bạn.

# %%
# Ô thiết lập - chạy đầu tiên, mỗi lần mở notebook.
import os
import sys
import urllib.request

REPO_RAW = "https://raw.githubusercontent.com/dongthethang2k15kkk/15-weeks-of-military-training/main"

# File của tuần này. Chỉ tải file chưa có trên máy.
FILE_TESTS = ("runner.py", "test_week5.py", "tien_ich_du_lieu.py")
FILE_DATA = ("khoang_cach_truoc.csv", "imu.csv", "obd.csv", "ma_loi.csv")

# Mở notebook từ thư mục week5/ trên máy: lùi ra thư mục gốc, nơi có sẵn tests/.
if not os.path.isdir("tests") and os.path.isdir(os.path.join("..", "tests")):
    os.chdir("..")

for thu_muc, danh_sach in (("tests", FILE_TESTS), ("data", FILE_DATA)):
    os.makedirs(thu_muc, exist_ok=True)
    for ten_file in danh_sach:
        duong_dan = os.path.join(thu_muc, ten_file)
        if not os.path.isfile(duong_dan):
            urllib.request.urlretrieve(f"{REPO_RAW}/{thu_muc}/{ten_file}", duong_dan)
open(os.path.join("tests", "__init__.py"), "a").close()

if os.getcwd() not in sys.path:
    sys.path.insert(0, os.getcwd())

from tests.test_week5 import (
    kiem_tra_1_1,
    kiem_tra_1_2,
    kiem_tra_1_3,
    kiem_tra_2_1,
    kiem_tra_2_2,
    kiem_tra_2_3,
    kiem_tra_3_1,
    kiem_tra_3_2,
    kiem_tra_3_3,
    kiem_tra_4_1,
    kiem_tra_4_2,
    kiem_tra_4_3,
    kiem_tra_4_4,
    kiem_tra_5_1,
    kiem_tra_du_an,
    kiem_tra_du_an_2,
    thu,
)

print("Moi truong san sang. Phien ban Python:", sys.version.split()[0])

# %% [markdown]
# ---
# ## Cách làm bài và chấm bài
#
# Mỗi bài tập gồm hai ô đi liền nhau: ô bạn viết code, và ô kiểm tra ngay dưới nó. Ô
# kiểm tra đọc các biến, hàm hoặc class mà ô trên tạo ra, nên **tên phải khớp từng chữ**.
#
# Mỗi đề bài có năm mục, đọc theo thứ tự:
#
# | Mục | Cho biết |
# |---|---|
# | **Đầu vào** | dữ liệu lấy từ đâu, và bạn có phải tự khai báo dữ liệu không |
# | **Bạn viết** | hàm, class hay đoạn code gán biến, tên là gì |
# | **Đầu ra** | hàm trả về gì, hoặc biến nào phải có giá trị gì |
# | **Ví dụ** | đầu vào cụ thể và kết quả đúng |
# | **Bộ chấm** | ô kiểm tra sẽ gọi hàm hay tạo object như thế nào |
#
# Trong ô code, dòng `# ---------- Dữ liệu cho sẵn, không sửa ----------` đánh dấu phần
# đề bài đã viết sẵn. Bạn viết ở dưới dòng `# ---------- Chỗ bạn viết ----------`.
#
# Tuần này phần lớn bài tập là đọc code. Ký hiệu đầu tên bài cho biết bạn phải làm gì:
#
# | Ký hiệu | Bạn làm |
# |---|---|
# | 🔍 Đọc và đoán | đọc đoạn code trong đề, ghi ra kết quả nó sẽ cho. Đoán xong mới được chạy thử |
# | 📝 Vết chạy | lần theo code bằng tay, ghi lại giá trị các biến qua từng bước |
# | 🐞 Sửa lỗi | ô code có sẵn một hàm chạy được nhưng sai ở vài trường hợp, tìm chỗ sai và sửa ngay trong ô đó |
# | 🧪 Tìm đầu vào | nghĩ ra một đầu vào làm hàm có lỗi trả kết quả sai |
# | 🎯 Tự viết | viết hàm hoặc class theo đề |
# | 📡 Dữ liệu | viết code đọc file dữ liệu của chuyến xe |
#
# Với bài 🔍 và 📝, đừng chép code vào ô rồi chạy để lấy đáp án, vì như thế bạn không tập được việc lần
# theo từng dòng. Ghi đáp án vào rồi chạy ô kiểm tra. Ô kiểm tra của hai dạng bài này không in đáp án:
# câu nào sai thì nó in một gợi ý chỉ chỗ cần đọc lại, bạn sửa đáp án rồi chạy lại. Khi mọi câu đã đúng,
# nó in thêm dòng "Vì sao" giải thích ngắn.
#
# Với bài 🐞, cuối ô code có sẵn vài dòng `thu(ten_ham, tham_so, ...)`. Mỗi dòng gọi hàm một lần và in
# kết quả, hàm báo lỗi thì in tên lỗi. Chạy ô trước khi sửa, so kết quả in ra với bảng ví dụ trong đề để
# biết hàm sai ở lời gọi nào. Bạn thêm dòng `thu(...)` khác tuỳ ý.
#
# 1. Sửa xong ô code phải chạy lại chính ô đó rồi mới chạy ô kiểm tra.
# 2. Chưa làm gì mà chạy ô kiểm tra thì nó báo FAIL. Đó là trạng thái bình thường lúc mới mở
#    notebook.
# 3. Với bài 🎯, 📡 và 🐞, dòng "mong đợi" trong báo lỗi là kết quả đúng của lời gọi đó. So nó với dòng
#    "thực tế" để biết lệch ở đâu.
#
# Chạy lại cả notebook từ đầu bằng `Runtime > Restart and run all` nếu thấy kết quả lộn xộn
# không giải thích được.

# %% [markdown]
# ---
# ## Bài 1 — Đếm bước và Big O
#
# Cùng một việc, cách này làm 10 bước, cách khác làm 10 000 bước. Với 10 mẫu cảm biến thì không ai
# thấy khác. Với 9001 mẫu IMU của chuyến xe, hay hàng triệu mẫu của cả một ngày chạy, thì khác nhau
# giữa chạy xong ngay và chờ vài phút. Bài này đo một thuật toán bằng cách đếm số bước, rồi xem
# số bước tăng thế nào khi dữ liệu lớn lên.
#
# Thời lượng: khoảng 60 phút.
#
# #### 📖 Cú pháp
#
# | Cú pháp | Nghĩa | Ví dụ |
# |---|---|---|
# | `dem += 1` đặt trong vòng lặp | đếm số lần một việc được làm, ở đây là số bước | `so_lan_so_sanh += 1` |
# | một vòng `for` qua `n` phần tử | làm `n` bước, viết là `O(n)` | tìm giá trị lớn nhất |
# | hai vòng `for` lồng nhau, mỗi vòng `n` lần | làm $n \times n = n^2$ bước, viết là `O(n²)` | so mọi cặp mẫu với nhau |
# | `x in ds` với `ds` là `list` | Python so `x` với từng phần tử, `O(n)` | `113.1 in moc_thoi_gian` |
# | `x in s` với `s` là `set` hoặc `dict` | tra thẳng tới chỗ cất `x`, gần như không phụ thuộc `n`, `O(1)` | `"P0113" in cac_ma` |
#
# #### ⚠️ Lỗi hay gặp
#
# - Đặt `dem = 0` bên trong vòng lặp thì mỗi vòng lại đếm lại từ 0. Khởi tạo biến đếm trước vòng lặp.
# - Đặt `dem += 1` sau `return` hay sau `break` thì lần so sánh cuối không được đếm. Đếm ngay trước
#   phép so sánh.
# - Đem số giây của hai máy ra so thì không công bằng: máy nhanh chạy code chậm vẫn có thể xong trước.
#   Số bước thì máy nào cũng như nhau, nên Big O tính theo số bước.

# %%
# 💻 Ví dụ: đếm số lần so sánh khi tìm tốc độ lớn nhất
toc_do = [0, 12, 25, 40, 40, 38, 52, 65, 61, 30]

lon_nhat = toc_do[0]
so_lan_so_sanh = 0
for v in toc_do:
    so_lan_so_sanh += 1          # mỗi phần tử so một lần
    if v > lon_nhat:
        lon_nhat = v

print(lon_nhat, so_lan_so_sanh)    # 65 10

# %% [markdown]
# 10 phần tử, 10 lần so sánh. List dài gấp đôi thì số lần so sánh cũng gấp đôi.

# %%
# 💻 Ví dụ: hai vòng lồng nhau, đếm cặp mẫu có cùng tốc độ
so_cap_trung = 0
so_lan_so_sanh = 0
for i in range(len(toc_do)):
    for j in range(len(toc_do)):
        so_lan_so_sanh += 1
        if i < j and toc_do[i] == toc_do[j]:
            so_cap_trung += 1

print(so_cap_trung, so_lan_so_sanh)    # 1 100

# %% [markdown]
# Vẫn 10 phần tử, nhưng vòng trong chạy đủ 10 lần cho mỗi lần của vòng ngoài: $10 \times 10 = 100$
# lần so sánh. Cặp trùng duy nhất là hai mẫu `40`.

# %%
# 💻 Ví dụ: cho n lớn dần, đếm lại hai cách
def dem_mot_vong(n):
    dem = 0
    for i in range(n):
        dem += 1
    return dem


def dem_hai_vong(n):
    dem = 0
    for i in range(n):
        for j in range(n):
            dem += 1
    return dem


for n in [10, 100, 1000]:
    print(n, dem_mot_vong(n), dem_hai_vong(n))

# %% [markdown]
# | `n` | một vòng: `n` bước | hai vòng lồng: `n²` bước |
# |---|---|---|
# | 10 | 10 | 100 |
# | 100 | 100 | 10 000 |
# | 1 000 | 1 000 | 1 000 000 |
#
# `n` tăng 100 lần (từ 10 lên 1000): cột một vòng tăng đúng 100 lần, cột hai vòng tăng 10 000 lần.
# Big O mô tả đúng điều này: số bước tăng theo `n` nhanh cỡ nào.
#
# Khi viết Big O chỉ giữ phần tăng nhanh nhất, bỏ hằng số:
#
# - một vòng làm 3 việc, cộng 5 dòng khởi tạo: $3n + 5$ bước, viết là `O(n)`.
# - hai vòng lồng mà vòng trong chỉ chạy từ `i + 1`: khoảng $\dfrac{n^2}{2}$ bước, vẫn là `O(n²)`.
#
# Xếp từ nhanh đến chậm, các mức sẽ gặp trong tuần này:
#
# | Big O | Tên | Gặp ở |
# |---|---|---|
# | `O(1)` | hằng số, không phụ thuộc `n` | tra `dict`, `set`, bảng băm (Bài 5) |
# | `O(log n)` | mỗi bước bỏ đi một nửa | tìm kiếm nhị phân (Bài 4) |
# | `O(n)` | một vòng qua dữ liệu | tìm tuyến tính (bài này) |
# | `O(n log n)` | | Merge Sort (Bài 3) |
# | `O(n²)` | hai vòng lồng | sắp xếp chọn (Bài 3) |

# %%
# 💻 Ví dụ: đếm số lần một giá trị xuất hiện, luôn đi hết list
def dem_xuat_hien(ds, x):
    so_lan = 0
    so_lan_so_sanh = 0
    for gia_tri in ds:
        so_lan_so_sanh += 1
        if gia_tri == x:
            so_lan += 1
    return so_lan, so_lan_so_sanh


print(dem_xuat_hien(toc_do, 40))    # (2, 10)
print(dem_xuat_hien(toc_do, 0))     # (1, 10)

# %% [markdown]
# Muốn đếm hết thì phải xem hết, nên lúc nào cũng 10 lần so sánh. Việc tìm vị trí đầu tiên thì khác:
# thấy là dừng được ngay.
#
# - Trường hợp tốt nhất: phần tử cần tìm đứng đầu list, 1 lần so sánh.
# - Trường hợp xấu nhất: phần tử đứng cuối hoặc không có trong list, `n` lần so sánh.
#
# Big O của một thuật toán tìm kiếm thường nói về trường hợp xấu nhất, nên tìm tuyến tính là `O(n)`.

# %%
# 💻 Ví dụ: x in list và x in set, đo bằng giây
import time

so_list = list(range(100000))
so_set = set(so_list)

bat_dau = time.perf_counter()
for lan in range(200):
    99999 in so_list
print("list:", round(time.perf_counter() - bat_dau, 4), "giay")

bat_dau = time.perf_counter()
for lan in range(200):
    99999 in so_set
print("set: ", round(time.perf_counter() - bat_dau, 4), "giay")

# %% [markdown]
# Cùng 100 000 số, cùng hỏi 200 lần. `list` phải so `99999` với từng số từ đầu tới cuối, `set` thì
# không. Số giây trên máy bạn sẽ khác, nhưng `set` luôn nhanh hơn hàng nghìn lần. Bài 5 giải thích
# `set` làm thế nào.

# %% [markdown]
# ### 🔍 Bài tập 1.1 — Đọc code, đoán Big O
#
# **Đầu vào:** năm hàm dưới đây. Bạn chỉ đọc, không cần chạy.
#
# ```python
# # a
# def tong(ds):
#     s = 0
#     for x in ds:
#         s += x
#     return s
#
# # b
# def phan_tu_cuoi(ds):
#     return ds[-1]
#
# # c
# def co_cap_gan_nhau(ds):
#     for i in range(len(ds)):
#         for j in range(len(ds)):
#             if i != j and ds[i] == ds[j]:
#                 return True
#     return False
#
# # d
# def so_lan_chia_doi(n):
#     dem = 0
#     while n > 1:
#         n = n // 2
#         dem += 1
#     return dem
#
# # e
# def co_ma_lap_lai(cac_ma):
#     for i in range(len(cac_ma)):
#         if cac_ma[i] in cac_ma[i + 1:]:
#             return True
#     return False
# ```
#
# **Bạn viết:** chọn Big O của từng hàm theo trường hợp xấu nhất, `n` là độ dài list (hàm `d` thì `n`
# là chính tham số). Trên Colab, mỗi dòng `big_o_a` đến `big_o_e` có một ô chọn ở bên phải ô code: bấm
# vào và chọn một trong bốn đáp án, Colab tự ghi lựa chọn vào code. Mở bằng công cụ khác thì sửa thẳng
# chuỗi trong dấu nháy thành một trong `"O(1)"`, `"O(log n)"`, `"O(n)"`, `"O(n^2)"`.
#
# **Đầu ra:** năm biến `big_o_a` đến `big_o_e`, gom vào dict `big_o` ở cuối ô (dòng đó đã viết sẵn).
#
# **Ví dụ:** hàm `dem_xuat_hien` ở trên luôn đi hết list một lần, nên là `"O(n)"`.
#
# **Bộ chấm:** chấm từng hàm, không in đáp án. Còn để `"chua chon"` thì tính là chưa làm.

# %%
big_o_a = "chua chon"  # @param ["chua chon", "O(1)", "O(log n)", "O(n)", "O(n^2)"]
big_o_b = "chua chon"  # @param ["chua chon", "O(1)", "O(log n)", "O(n)", "O(n^2)"]
big_o_c = "chua chon"  # @param ["chua chon", "O(1)", "O(log n)", "O(n)", "O(n^2)"]
big_o_d = "chua chon"  # @param ["chua chon", "O(1)", "O(log n)", "O(n)", "O(n^2)"]
big_o_e = "chua chon"  # @param ["chua chon", "O(1)", "O(log n)", "O(n)", "O(n^2)"]

big_o = {"a": big_o_a, "b": big_o_b, "c": big_o_c, "d": big_o_d, "e": big_o_e}

# %%
kiem_tra_1_1(big_o)

# %%
# 💻 Ví dụ: tìm mốc phanh gấp 113.1 s trong 3601 mốc LiDAR
moc_lidar = []
with open("data/khoang_cach_truoc.csv") as f:
    next(f)
    for dong in f:
        moc_lidar.append(float(dong.split(",")[0]))

so_lan_so_sanh = 0
for t in moc_lidar:
    so_lan_so_sanh += 1
    if t == 113.1:
        break

print(len(moc_lidar), so_lan_so_sanh)    # 3601 2263

# %% [markdown]
# Mốc 113.1 nằm ở dòng thứ 2263, nên phải so 2263 lần. Bài 4 tìm lại các mốc trong cùng log này với
# không quá 12 bước.
#
# ### 🎯 Bài tập 1.2 — Tìm tuyến tính có đếm bước
#
# **Đầu vào:** tham số `ds` (list) và `x` do bộ chấm tự truyền vào. Bạn không cần khai báo dữ liệu.
#
# **Bạn viết:** hàm `tim_tuyen_tinh(ds, x)`: đi từ đầu list, so từng phần tử với `x`, thấy thì dừng
# ngay. Đếm số lần đã so sánh `ds[i] == x`. Không dùng `ds.index(x)` hay `x in ds`.
#
# **Đầu ra:** tuple `(chi_so, so_lan_so_sanh)`. `chi_so` là vị trí đầu tiên của `x`, không có thì là
# `-1`.
#
# **Ví dụ:**
#
# | Lời gọi | Kết quả |
# |---|---|
# | `tim_tuyen_tinh([100, 150, 200], 200)` | `(2, 3)` |
# | `tim_tuyen_tinh([100, 150, 200], 100)` | `(0, 1)` |
# | `tim_tuyen_tinh([100, 150, 200], 999)` | `(-1, 3)` |
# | `tim_tuyen_tinh([7, 7, 7], 7)` | `(0, 1)` |
# | `tim_tuyen_tinh([], 5)` | `(-1, 0)` |
#
# **Bộ chấm:** gọi hàm 5 lần, đúng như bảng trên.

# %%
def tim_tuyen_tinh(ds, x):
    # TODO: đếm số lần so sánh; thấy x thì return (i, so_lan); hết list thì return (-1, so_lan)
    pass  # Bỏ pass khi hoàn thiện hàm


# %%
kiem_tra_1_2(tim_tuyen_tinh)

# %% [markdown]
# ### 🐞 Bài tập 1.3 — Sửa hàm bỏ trùng cho nhanh
#
# Hàm `loai_trung` dưới đây cho kết quả đúng: bỏ các mã lặp lại, giữ thứ tự lần gặp đầu tiên. Nhưng
# với log của cả một ngày chạy, nó chậm tới mức phải chờ vài phút.
#
# **Đầu vào:** tham số `ds` (list) do bộ chấm tự truyền vào. Bạn không cần khai báo dữ liệu.
#
# **Bạn làm:**
#
# 1. Đọc hàm, chỉ ra vì sao nó là `O(n²)` dù chỉ có một chữ `for`.
# 2. Sửa ngay trong ô cho hàm chạy `O(n)`: dùng thêm một `set` để nhớ các giá trị đã gặp, hỏi `in` trên
#    `set` đó. List kết quả vẫn giữ nguyên như bản cũ.
#
# **Đầu ra:** list mới, mỗi giá trị chỉ một lần, theo thứ tự gặp đầu tiên.
#
# **Ví dụ:**
#
# | Lời gọi | Kết quả |
# |---|---|
# | `loai_trung(["P0113", "P0113", "C0035"])` | `["P0113", "C0035"]` |
# | `loai_trung(["C0035", "P0113", "C0035", "U0121", "P0113"])` | `["C0035", "P0113", "U0121"]` |
# | `loai_trung([])` | `[]` |
#
# **Bộ chấm:** gọi hàm 4 lần, rồi đưa vào 302 phần tử có 300 giá trị khác nhau và đếm số lần so sánh
# `==`. Bản cũ so khoảng 45 000 lần nên không đạt; bản đúng chỉ được so tối đa 600 lần.

# %%
def loai_trung(ds):
    ket_qua = []
    for x in ds:
        if x not in ket_qua:
            ket_qua.append(x)
    return ket_qua


thu(loai_trung, ["P0113", "P0113", "C0035"])
thu(loai_trung, [])

# %%
kiem_tra_1_3(loai_trung)

# %% [markdown]
# ---
# ## Bài 2 — Đệ quy
#
# Hàm đệ quy là hàm tự gọi lại chính nó, mỗi lần với một bài toán nhỏ hơn. Ví dụ: tổng quãng đường
# của 5 đoạn đường bằng đoạn thứ nhất cộng tổng của 4 đoạn còn lại; tổng 4 đoạn bằng đoạn đầu cộng tổng
# 3 đoạn còn lại; cứ thế cho tới khi không còn đoạn nào, tổng là 0.
#
# Thời lượng: khoảng 75 phút.
#
# Mọi hàm đệ quy có hai phần:
#
# - **Điều kiện dừng** (base case): bài toán đủ nhỏ để trả lời ngay, không gọi lại nữa.
# - **Bước đệ quy** (recursive step): gọi lại chính hàm với bài toán nhỏ hơn, rồi dùng kết quả đó.
#
# #### 📖 Cú pháp
#
# | Cú pháp | Nghĩa | Ví dụ |
# |---|---|---|
# | `if <bài toán đủ nhỏ>: return <giá trị>` | điều kiện dừng, đặt ở đầu hàm | `if n == 0: return 0` |
# | `return ... ten_ham(<bài toán nhỏ hơn>)` | bước đệ quy: gọi lại chính hàm, dùng kết quả trả về | `return n + tong_den_n(n - 1)` |
# | `ds[0]`, `ds[1:]` | phần tử đầu, và list mới gồm phần còn lại. `ds[1:]` ngắn hơn `ds` một phần tử | `[120, 300, 80][1:]` → `[300, 80]` |
# | `[x] + ten_ham(...)` | ghép một phần tử với list mà lần gọi đệ quy trả về | `[n] + dem_nguoc_thanh_list(n - 1)` |
# | `RecursionError` | lỗi khi hàm gọi lại chính nó quá nhiều lớp mà chưa dừng | quên điều kiện dừng |
#
# #### ⚠️ Lỗi hay gặp
#
# - Quên điều kiện dừng thì hàm gọi mãi, Python dừng lại và báo `RecursionError: maximum recursion
#   depth exceeded`.
# - Có điều kiện dừng nhưng bước đệ quy không làm bài toán nhỏ đi (gọi lại với đúng tham số cũ, hoặc
#   `n + 1` thay vì `n - 1`) thì cũng không bao giờ tới điểm dừng.
# - Gọi đệ quy mà quên `return` ở trước: lần gọi con tính xong nhưng kết quả bị bỏ, hàm trả về `None`.
# - Hàm đệ quy trả về list thì điều kiện dừng cũng phải trả về list (thường là `[]`), không phải `0`
#   hay `None`, để còn ghép được bằng `+`.

# %%
# 💻 Ví dụ: đếm ngược khởi động
def dem_nguoc_khoi_dong(n):
    if n == 0:                       # điều kiện dừng
        print("Khoi dong!")
        return
    print(n)
    dem_nguoc_khoi_dong(n - 1)       # bước đệ quy: bài toán nhỏ hơn 1


dem_nguoc_khoi_dong(3)

# %% [markdown]
# `dem_nguoc_khoi_dong(3)` in `3` rồi gọi `dem_nguoc_khoi_dong(2)`, cái đó in `2` rồi gọi
# `dem_nguoc_khoi_dong(1)`, ... cho tới `dem_nguoc_khoi_dong(0)` thì in `Khoi dong!` và dừng.

# %%
# 💻 Ví dụ: quên điều kiện dừng
def dem_nguoc_quen_dung(n):
    return dem_nguoc_quen_dung(n - 1)    # không có if nào để dừng


try:
    dem_nguoc_quen_dung(3)
except RecursionError as loi:
    print("RecursionError:", loi)

# %% [markdown]
# Hàm gọi lần lượt với `3`, `2`, `1`, `0`, `-1`, `-2`, ... cho tới khi Python dừng nó lại. Mỗi lần gọi chưa xong chiếm một chỗ trong
# bộ nhớ (gọi là **call stack**), nên Python giới hạn số lớp gọi lồng nhau.

# %%
# 💻 Ví dụ: đệ quy trả về một số
def tong_den_n(n):
    if n == 0:                       # điều kiện dừng
        return 0
    return n + tong_den_n(n - 1)     # bước đệ quy


print(tong_den_n(4))    # 10

# %% [markdown]
# Vết chạy `tong_den_n(4)`. Mỗi lớp phải chờ lớp bên dưới trả về rồi mới cộng được:
#
# | Lớp | Lời gọi | Đang chờ |
# |---|---|---|
# | 0 | `tong_den_n(4)` | `4 + tong_den_n(3)` |
# | 1 | `tong_den_n(3)` | `3 + tong_den_n(2)` |
# | 2 | `tong_den_n(2)` | `2 + tong_den_n(1)` |
# | 3 | `tong_den_n(1)` | `1 + tong_den_n(0)` |
# | 4 | `tong_den_n(0)` | chạm điều kiện dừng, trả về `0` |
# | 3 | (tiếp) | `1 + 0 = 1`, trả về `1` |
# | 2 | (tiếp) | `2 + 1 = 3`, trả về `3` |
# | 1 | (tiếp) | `3 + 3 = 6`, trả về `6` |
# | 0 | (tiếp) | `4 + 6 = 10`, trả về `10` |
#
# Đi xuống 4 lớp để gọi, rồi đi ngược lên 4 lớp để cộng.

# %%
# 💻 Ví dụ: đệ quy trên list - tổng quãng đường các đoạn
def tong_quang_duong(cac_doan):
    if cac_doan == []:                                  # điều kiện dừng: không còn đoạn nào
        return 0
    return cac_doan[0] + tong_quang_duong(cac_doan[1:])   # đoạn đầu + tổng phần còn lại


print(tong_quang_duong([120, 300, 80]))    # 500

# %% [markdown]
# Vết chạy `tong_quang_duong([120, 300, 80])`:
#
# | Lớp | Lời gọi | `cac_doan[0]` | Đang chờ |
# |---|---|---|---|
# | 0 | `tong_quang_duong([120, 300, 80])` | `120` | `120 + tong_quang_duong([300, 80])` |
# | 1 | `tong_quang_duong([300, 80])` | `300` | `300 + tong_quang_duong([80])` |
# | 2 | `tong_quang_duong([80])` | `80` | `80 + tong_quang_duong([])` |
# | 3 | `tong_quang_duong([])` | | chạm điều kiện dừng, trả về `0` |
# | 2 | (tiếp) | | `80 + 0 = 80` |
# | 1 | (tiếp) | | `300 + 80 = 380` |
# | 0 | (tiếp) | | `120 + 380 = 500` |
#
# Mỗi lần gọi, `cac_doan[1:]` ngắn hơn một phần tử, nên chắc chắn có lúc list rỗng và hàm dừng.

# %%
# 💻 Ví dụ: đệ quy gom list
def dem_nguoc_thanh_list(n):
    if n == 0:                                   # điều kiện dừng: list rỗng
        return []
    return [n] + dem_nguoc_thanh_list(n - 1)     # ghép [n] với list của lớp dưới


print(dem_nguoc_thanh_list(3))    # [3, 2, 1]

# %% [markdown]
# Vết chạy `dem_nguoc_thanh_list(3)`:
#
# | Lớp | Lời gọi | Trả về |
# |---|---|---|
# | 0 | `dem_nguoc_thanh_list(3)` | `[3] + dem_nguoc_thanh_list(2)` |
# | 1 | `dem_nguoc_thanh_list(2)` | `[2] + dem_nguoc_thanh_list(1)` |
# | 2 | `dem_nguoc_thanh_list(1)` | `[1] + dem_nguoc_thanh_list(0)` |
# | 3 | `dem_nguoc_thanh_list(0)` | `[]`, chạm điều kiện dừng |
# | 2 | (tiếp) | `[1] + [] = [1]` |
# | 1 | (tiếp) | `[2] + [1] = [2, 1]` |
# | 0 | (tiếp) | `[3] + [2, 1] = [3, 2, 1]` |

# %%
# 💻 Ví dụ: gọi quá sâu
print("Gioi han so lop:", sys.getrecursionlimit())
print(tong_den_n(500))
try:
    print(tong_den_n(100000))
except RecursionError:
    print("tong_den_n(100000): RecursionError")

# %% [markdown]
# Hàm đúng, có điều kiện dừng, nhưng 100 000 lớp vượt giới hạn của Python. Đệ quy tốn thêm bộ nhớ cho
# mỗi lớp đang chờ. Việc chỉ cần một vòng `for` (như cộng tổng) thì vòng `for` gọn và an toàn hơn. Đệ
# quy đáng dùng khi bài toán tự chia thành các bài toán con cùng dạng, như Tháp Hà Nội và Merge Sort ở
# dưới.

# %% [markdown]
# ### 📝 Bài tập 2.1 — Vết chạy hàm đảo chuỗi
#
# **Đầu vào:** hàm dưới đây và lời gọi `dao_chuoi("P01")`. Bạn chỉ đọc, không cần chạy.
#
# ```python
# def dao_chuoi(s):
#     if s == "":
#         return ""
#     return dao_chuoi(s[1:]) + s[0]
# ```
#
# **Bạn viết:** lần theo lời gọi `dao_chuoi("P01")` như bảng vết chạy của `tong_quang_duong` ở trên, rồi
# gán hai list:
#
# - `cac_loi_goi`: tham số `s` của mỗi lần hàm được gọi, theo thứ tự gọi (lớp ngoài cùng trước).
# - `cac_gia_tri_tra_ve`: giá trị mỗi lần gọi trả về, theo thứ tự trả về (lần nào `return` trước thì
#   đứng trước).
#
# **Đầu ra:** hai list chuỗi, mỗi list 4 phần tử.
#
# **Ví dụ:** với `dao_chuoi("ab")`: `cac_loi_goi` là `["ab", "b", ""]`, `cac_gia_tri_tra_ve` là
# `["", "b", "ba"]`.
#
# **Bộ chấm:** so hai list.

# %%
cac_loi_goi = None           # TODO
cac_gia_tri_tra_ve = None    # TODO

# %%
kiem_tra_2_1(cac_loi_goi, cac_gia_tri_tra_ve)

# %% [markdown]
# Các hàm trên chỉ gọi lại chính nó một lần. Tháp Hà Nội ở bài sau gọi hai lần trong cùng một
# thân hàm, rồi nối hai kết quả lại. Ví dụ dưới cùng khuôn đó nhưng đơn giản hơn:

# %%
# 💻 Ví dụ: hai lời gọi đệ quy trong một thân hàm
def de_quy_hai_nhanh(n):
    if n == 0:                                                     # điều kiện dừng
        return [0]
    return de_quy_hai_nhanh(n - 1) + [n] + de_quy_hai_nhanh(n - 1)   # 2 lời gọi đệ quy


print(de_quy_hai_nhanh(1))    # [0, 1, 0]
print(de_quy_hai_nhanh(2))    # [0, 1, 0, 2, 0, 1, 0]

# %% [markdown]
# `de_quy_hai_nhanh(2)` gọi `de_quy_hai_nhanh(1)` hai lần, mỗi lần ra `[0, 1, 0]`, rồi chèn `[2]` vào
# giữa. Độ dài kết quả là 1, 3, 7 khi `n` là 0, 1, 2: mỗi lần `n` tăng 1 thì gấp đôi rồi cộng 1.
#
# ### 🔍 Bài tập 2.2 — Đọc Tháp Hà Nội
#
# Có ba cột `A`, `B`, `C`. Cột `A` có `so_dia` cái đĩa, to dưới nhỏ trên. Phải chuyển hết sang cột `C`,
# mỗi lần chỉ chuyển một đĩa, và không bao giờ đặt đĩa to lên đĩa nhỏ. Hàm dưới đây trả về list các
# bước, mỗi bước là tuple `(cột lấy đĩa, cột đặt đĩa)`:
#
# ```python
# def thap_ha_noi(so_dia, cot_nguon="A", cot_dich="C", cot_trung_gian="B"):
#     if so_dia == 0:
#         return []
#     return (thap_ha_noi(so_dia - 1, cot_nguon, cot_trung_gian, cot_dich)   # (1)
#             + [(cot_nguon, cot_dich)]                                      # (2)
#             + thap_ha_noi(so_dia - 1, cot_trung_gian, cot_dich, cot_nguon))  # (3)
# ```
#
# Đọc theo ý: (1) dời `so_dia - 1` đĩa nhỏ hơn sang cột trung gian cho khỏi vướng, (2) chuyển đĩa lớn
# nhất sang cột đích, (3) dời `so_dia - 1` đĩa kia từ cột trung gian chồng lên đĩa lớn. Để ý thứ tự tham
# số ở (1) và (3): cột nào đóng vai nguồn, đích, trung gian đã đổi chỗ.
#
# **Đầu vào:** hàm trên. Bạn chỉ đọc, không cần chạy.
#
# **Bạn viết:** điền dict `du_doan_2_2`:
#
# - `"a"`: kết quả `thap_ha_noi(2)`, list các tuple.
# - `"b"`: `thap_ha_noi(3)[3]`, tức bước thứ tư khi có 3 đĩa. Gợi ý: đó là bước nào trong ba phần (1),
#   (2), (3)?
# - `"c"`: `len(thap_ha_noi(10))`. Gợi ý: đếm số bước với 1, 2, 3 đĩa, tìm quy luật như `de_quy_hai_nhanh`.
#
# **Đầu ra:** dict `du_doan_2_2` có ba khoá `"a"`, `"b"`, `"c"`.
#
# **Ví dụ:** `thap_ha_noi(1)` gọi `thap_ha_noi(0, ...)` hai lần, cả hai trả `[]`, nên kết quả là
# `[] + [("A", "C")] + []` = `[("A", "C")]`.
#
# **Bộ chấm:** chạy hàm trên và so từng khoá.

# %%
du_doan_2_2 = {
    "a": None,    # TODO
    "b": None,    # TODO
    "c": None,    # TODO
}

# %%
kiem_tra_2_2(du_doan_2_2)

# %% [markdown]
# Một hàm chạy đúng với một ví dụ bình thường chưa chắc đã đúng. Muốn biết thì thử nó với những đầu vào
# dễ làm hàm sai. Hàm dưới đây chạy đúng với ví dụ đầu tiên:

# %%
# 💻 Ví dụ: thử một hàm với các trường hợp biên
def lon_nhat(ds):
    ket_qua = 0
    for x in ds:
        if x > ket_qua:
            ket_qua = x
    return ket_qua


for dau_vao in [[3.0, 8.0, 5.0], [8.0], [], [-7.1, -2.5, -3.0]]:
    print(dau_vao, "->", lon_nhat(dau_vao))

# %% [markdown]
# `[3.0, 8.0, 5.0]` và `[8.0]` cho `8.0`, đúng. Nhưng list rỗng cho `0` dù không có phần tử nào. List
# `ax` lúc phanh, toàn số âm, cũng cho `0`, đúng ra phải là `-2.5`. Lỗi nằm ở dòng `ket_qua = 0`: hàm
# ngầm cho rằng mọi giá trị đều dương.
#
# Danh sách đầu vào nên thử với mọi hàm nhận list:
#
# | Thử | Vì sao |
# |---|---|
# | list rỗng `[]` | hay quên, dễ báo `IndexError` hoặc chia cho 0 |
# | list 1 phần tử | điều kiện dừng của đệ quy, vòng lặp chạy đúng một lần |
# | giá trị bằng ngưỡng | phân biệt `<` với `<=` |
# | giá trị cần tìm ở đầu và ở cuối list | lệch một đơn vị ở chỉ số |
# | giá trị không có trong list | nhánh "không tìm thấy" |
# | số âm, số 0 | giá trị khởi tạo như `0` ở trên |
#
# #### 📖 Đọc được
#
# | Cú pháp | Nghĩa | Ví dụ |
# |---|---|---|
# | `a if dk else b` | biểu thức có điều kiện: ra `a` khi `dk` đúng, ra `b` khi sai. Viết gọn khối `if/else` gán một biến | `dau = 1 if kc <= 5.0 else 0` |
#
# ### 🐞 Bài tập 2.3 — Sửa hàm đếm cảnh báo
#
# Hàm `dem_canh_bao(ds, nguong)` phải đếm số khoảng cách `<= nguong` bằng đệ quy. Bản dưới đây cho đúng
# `2` với ví dụ `[12.0, 4.5, 3.0, 8.0]`, ngưỡng `5.0`, nhưng sai ở hai trường hợp trong bảng thử ở trên.
#
# **Đầu vào:** tham số `ds` (list khoảng cách, mét) và `nguong` do bộ chấm tự truyền vào. Bạn không cần
# khai báo dữ liệu.
#
# **Bạn làm:** chạy ô, xem các dòng `thu(...)` in ra gì, so với bảng ví dụ để tìm hai chỗ sai, rồi sửa
# ngay trong ô. Hàm vẫn phải là đệ quy, không dùng `for` hay `while`.
#
# **Đầu ra:** số `int` phần tử `<= nguong`.
#
# **Ví dụ:**
#
# | Lời gọi | Kết quả đúng |
# |---|---|
# | `dem_canh_bao([12.0, 4.5, 3.0, 8.0], 5.0)` | `2` |
# | `dem_canh_bao([], 5.0)` | `0` |
# | `dem_canh_bao([5.0, 6.0], 5.0)` | `1` |
#
# **Bộ chấm:** gọi hàm 5 lần, rồi kiểm tra trong thân hàm có lời gọi `dem_canh_bao(...)`.

# %%
def dem_canh_bao(ds, nguong):
    if len(ds) == 1:
        return 1 if ds[0] <= nguong else 0
    dau = 1 if ds[0] < nguong else 0
    return dau + dem_canh_bao(ds[1:], nguong)


thu(dem_canh_bao, [12.0, 4.5, 3.0, 8.0], 5.0)
thu(dem_canh_bao, [], 5.0)
thu(dem_canh_bao, [5.0, 6.0], 5.0)

# %%
kiem_tra_2_3(dem_canh_bao)

# %% [markdown]
# ---
# ## Bài 3 — Sắp xếp
#
# Sắp xếp là việc làm trước của rất nhiều việc khác: lấy 5 lần phanh mạnh nhất, tìm vật cản gần nhất,
# tìm nhị phân (Bài 4). Bài này so hai cách sắp: **sắp xếp chọn** dễ viết nhưng `O(n²)`, và **Merge
# Sort** dùng đệ quy, `O(n log n)`.
#
# Thời lượng: khoảng 75 phút.
#
# #### 📖 Cú pháp
#
# | Cú pháp | Nghĩa | Ví dụ |
# |---|---|---|
# | `a, b = b, a` | đổi chỗ hai giá trị | `ds[i], ds[j] = ds[j], ds[i]` |
# | `len(ds) // 2` | chỉ số giữa list, luôn là số nguyên | `len([5, 2, 8, 1]) // 2` → `2` |
# | `ds[:giua]`, `ds[giua:]` | nửa trái và nửa phải, là hai list mới | `[5, 2, 8, 1][:2]` → `[5, 2]` |
# | `ds.extend(ds2)` | nối mọi phần tử của `ds2` vào cuối `ds` | `kq.extend([8])` |
# | `sorted(ds, key=ham)` | list mới xếp tăng dần theo `ham(x)` (đã gặp với class) | `sorted(vat_can, key=lay_khoang_cach)` |
# | `sorted(ds, key=ham, reverse=True)` | như trên nhưng giảm dần | lớn nhất đứng đầu |
# | `ds.sort(key=ham)` | sắp ngay trên `ds`, không tạo list mới, trả về `None` | `vat_can.sort(key=lay_khoang_cach)` |
# | `ds[:k]` | `k` phần tử đầu, dùng sau khi sắp để lấy `k` phần tử nhỏ nhất (hoặc lớn nhất) | `xep[:5]` |
#
# #### ⚠️ Lỗi hay gặp
#
# - `ds = ds.sort()` làm mất list, vì `.sort()` trả về `None`. Muốn list mới thì `sorted(ds)`.
# - `tron` hai list chưa sắp vẫn chạy, không báo lỗi, chỉ cho kết quả sai.
# - Trong `tron`, quên nối phần còn dư sau vòng `while` thì mất phần tử.
# - Merge Sort quên điều kiện dừng `len(ds) <= 1` thì list 1 phần tử bị chia mãi, `RecursionError`.
# - `giua = len(ds) / 2` cho ra `float`, cắt list báo `TypeError`. Dùng `//`.

# %%
# 💻 Ví dụ: sắp xếp chọn, có đếm số lần so sánh
def sap_xep_chon(ds):
    ds = ds[:]                               # chép ra list mới, không đụng list gốc
    so_lan_so_sanh = 0
    for i in range(len(ds)):
        vt_nho_nhat = i
        for j in range(i + 1, len(ds)):      # tìm phần tử nhỏ nhất trong phần chưa sắp
            so_lan_so_sanh += 1
            if ds[j] < ds[vt_nho_nhat]:
                vt_nho_nhat = j
        ds[i], ds[vt_nho_nhat] = ds[vt_nho_nhat], ds[i]    # đưa nó về vị trí i
    return ds, so_lan_so_sanh


print(sap_xep_chon([5, 2, 8, 1]))    # ([1, 2, 5, 8], 6)

# %% [markdown]
# Vết chạy `sap_xep_chon([5, 2, 8, 1])`:
#
# | `i` | Phần chưa sắp | Nhỏ nhất | Đổi chỗ | `ds` sau bước | So sánh thêm |
# |---|---|---|---|---|---|
# | 0 | `[5, 2, 8, 1]` | `1` | `5` ↔ `1` | `[1, 2, 8, 5]` | 3 |
# | 1 | `[2, 8, 5]` | `2` | không đổi | `[1, 2, 8, 5]` | 2 |
# | 2 | `[8, 5]` | `5` | `8` ↔ `5` | `[1, 2, 5, 8]` | 1 |
# | 3 | `[8]` | `8` | không đổi | `[1, 2, 5, 8]` | 0 |
#
# Tổng $3 + 2 + 1 = 6$ lần. Với `n` phần tử là $(n-1) + (n-2) + \dots + 1 = \dfrac{n(n-1)}{2}$ lần, cỡ
# $\dfrac{n^2}{2}$, nên sắp xếp chọn là `O(n²)`.

# %%
# 💻 Ví dụ: sắp xếp chọn trên 181 tốc độ của chuyến xe
toc_do_obd = []
with open("data/obd.csv") as f:
    next(f)
    for dong in f:
        toc_do_obd.append(int(dong.split(",")[1]))

xep, so_lan = sap_xep_chon(toc_do_obd)
print(len(toc_do_obd), xep[-3:], so_lan)    # 181 [63, 64, 65] 16290

# %% [markdown]
# $\dfrac{181 \times 180}{2} = 16\,290$, đúng như công thức. Với 9001 mẫu IMU sẽ là hơn 40 triệu lần.
#
# Merge Sort làm ít hơn nhiều, nhờ một ý: trộn hai list đã sắp thành một list sắp rất nhanh. Chỉ
# cần nhìn phần tử đầu của mỗi list, lấy cái nhỏ hơn, lặp lại.

# %%
# 💻 Ví dụ: tron hai list đã sắp
def tron(trai, phai):
    ket_qua = []
    i = 0                                   # vị trí đang xét ở trai
    j = 0                                   # vị trí đang xét ở phai
    while i < len(trai) and j < len(phai):
        if trai[i] <= phai[j]:
            ket_qua.append(trai[i])
            i += 1
        else:
            ket_qua.append(phai[j])
            j += 1
    ket_qua.extend(trai[i:])                # bên nào còn dư thì nối thẳng vào cuối
    ket_qua.extend(phai[j:])
    return ket_qua


print(tron([2, 5], [1, 8]))    # [1, 2, 5, 8]

# %% [markdown]
# Vết chạy `tron([2, 5], [1, 8])`:
#
# | Bước | `i` | `j` | So | Lấy | `ket_qua` |
# |---|---|---|---|---|---|
# | 1 | 0 | 0 | `2` với `1` | `1` từ `phai`, `j = 1` | `[1]` |
# | 2 | 0 | 1 | `2` với `8` | `2` từ `trai`, `i = 1` | `[1, 2]` |
# | 3 | 1 | 1 | `5` với `8` | `5` từ `trai`, `i = 2` | `[1, 2, 5]` |
# | 4 | 2 | 1 | `trai` hết, dừng `while` | nối `phai[1:]` = `[8]` | `[1, 2, 5, 8]` |
#
# Mỗi phần tử được lấy ra đúng một lần, nên trộn hai list tổng cộng `n` phần tử tốn không quá `n` lần
# so sánh.

# %%
# 💻 Ví dụ: tron hai list chưa sắp
print(tron([5, 2], [1, 8]))    # [1, 5, 2, 8] - sai, mà không báo lỗi

# %% [markdown]
# `tron` chỉ nhìn phần tử đầu, nó tin rằng mỗi bên đã sắp sẵn. Vậy trước khi trộn phải sắp từng nửa.
# Sắp từng nửa bằng cách nào? Bằng chính Merge Sort, gọi đệ quy:

# %%
# 💻 Ví dụ: merge_sort
def merge_sort(ds):
    if len(ds) <= 1:                 # điều kiện dừng: 0 hoặc 1 phần tử đã là list đã sắp
        return ds
    giua = len(ds) // 2
    trai = merge_sort(ds[:giua])     # đệ quy sắp nửa trái
    phai = merge_sort(ds[giua:])     # đệ quy sắp nửa phải
    return tron(trai, phai)          # trộn hai nửa đã sắp


so_goc = [5, 2, 8, 1]
print(merge_sort(so_goc))    # [1, 2, 5, 8]
print(so_goc)                # [5, 2, 8, 1] - list gốc không đổi

# %% [markdown]
# Vết chạy `merge_sort([5, 2, 8, 1])`:
#
# | Lớp | Lời gọi | Việc |
# |---|---|---|
# | 0 | `merge_sort([5, 2, 8, 1])` | chia thành `[5, 2]` và `[8, 1]` |
# | 1 | `merge_sort([5, 2])` | chia thành `[5]` và `[2]` |
# | 2 | `merge_sort([5])`, `merge_sort([2])` | 1 phần tử, trả về luôn |
# | 1 | `tron([5], [2])` | `[2, 5]` |
# | 1 | `merge_sort([8, 1])` | chia, rồi `tron([8], [1])` → `[1, 8]` |
# | 0 | `tron([2, 5], [1, 8])` | `[1, 2, 5, 8]` |
#
# Tính chất của Merge Sort:
#
# 1. `tron(a, b)` chỉ đúng khi `a` và `b` đã sắp. Vì thế phải đệ quy sắp từng nửa trước.
# 2. List 0 hoặc 1 phần tử tự nó đã sắp. Đó là điều kiện dừng.
# 3. `ds[:giua]` và `ds[giua:]` là list mới, `tron` tạo list mới, nên list gốc không đổi.
# 4. Chia đôi liên tiếp thì sau khoảng $\log_2 n$ lần còn 1 phần tử ($2^{10} = 1024$, nên 1000 phần tử
#    chia khoảng 10 lần). Mỗi tầng chia, các lần `tron` cộng lại tốn khoảng `n` so sánh. Tổng cộng cỡ
#    $n \log_2 n$, viết là `O(n log n)`.
# 5. `trai[i] <= phai[j]` (có dấu bằng) lấy phần tử bên trái trước khi hai bên bằng nhau, nên các phần tử
#    bằng nhau giữ đúng thứ tự cũ.

# %%
# 💻 Ví dụ: đếm số lần so sánh của Merge Sort
def merge_sort_dem(ds):
    """Như merge_sort, trả thêm số lần so sánh."""
    if len(ds) <= 1:
        return ds, 0
    giua = len(ds) // 2
    trai, dem_trai = merge_sort_dem(ds[:giua])
    phai, dem_phai = merge_sort_dem(ds[giua:])
    ket_qua, i, j, dem = [], 0, 0, dem_trai + dem_phai
    while i < len(trai) and j < len(phai):
        dem += 1
        if trai[i] <= phai[j]:
            ket_qua.append(trai[i])
            i += 1
        else:
            ket_qua.append(phai[j])
            j += 1
    ket_qua.extend(trai[i:])
    ket_qua.extend(phai[j:])
    return ket_qua, dem


ax_imu = []
with open("data/imu.csv") as f:
    next(f)
    for dong in f:
        ax_imu.append(float(dong.split(",")[1]))

print("181 toc do OBD:", merge_sort_dem(toc_do_obd)[1])    # 775
print("9001 mau ax IMU:", merge_sort_dem(ax_imu)[1])       # 102857

# %% [markdown]
# | Dữ liệu | `n` | Sắp xếp chọn, $\dfrac{n(n-1)}{2}$ | Merge Sort (đếm thật) |
# |---|---|---|---|
# | tốc độ OBD | 181 | 16 290 | 775 |
# | `ax` của IMU | 9 001 | 40 504 500 | 102 857 |
#
# Với 9001 mẫu, Merge Sort so sánh ít hơn khoảng 400 lần.
#
# Khi làm việc thật, người ta dùng `sorted(ds)` và `ds.sort()` có sẵn. Chúng cũng `O(n log n)` và nhận
# `key=ham` như đã dùng với list object. Đọc Merge Sort một lần để hiểu vì sao chúng nhanh.

# %%
# 💻 Ví dụ: sorted với key và reverse
vat_can = [
    {"ten": "coc", "khoang_cach": 5.2},
    {"ten": "xe_may", "khoang_cach": 1.1},
    {"ten": "nguoi", "khoang_cach": 3.0},
]


def lay_khoang_cach(vc):
    return vc["khoang_cach"]


gan_truoc = sorted(vat_can, key=lay_khoang_cach)
xa_truoc = sorted(vat_can, key=lay_khoang_cach, reverse=True)
print([vc["ten"] for vc in gan_truoc])    # ['xe_may', 'nguoi', 'coc']
print([vc["ten"] for vc in xa_truoc])     # ['coc', 'nguoi', 'xe_may']
print([vc["ten"] for vc in vat_can])      # ['coc', 'xe_may', 'nguoi'] - sorted không đổi list gốc

# %% [markdown]
# Hàm `lay_khoang_cach` chỉ có một dòng `return` và chỉ dùng một lần, để đưa cho `key=`. Với hàm nhỏ như
# vậy, Python có cách viết gọn ngay tại chỗ dùng: `lambda`.
#
# #### 📖 Đọc được
#
# | Cú pháp | Nghĩa | Ví dụ |
# |---|---|---|
# | `lambda x: biểu_thức` | hàm không tên, nhận `x`, trả về `biểu_thức`. Giống `def f(x): return biểu_thức` nhưng viết ngay tại chỗ dùng | `lambda vc: vc["khoang_cach"]` |
# | `sorted(ds, key=lambda x: ...)` | sắp theo giá trị của `lambda` với từng phần tử | `sorted(vat_can, key=lambda vc: vc["khoang_cach"])` |
#
# Đọc `lambda vc: vc["khoang_cach"]` thành câu: "nhận một vật cản `vc`, trả về khoảng cách của nó".

# %%
# 💻 Ví dụ: cùng một việc, viết bằng def và bằng lambda
gan_truoc_def = sorted(vat_can, key=lay_khoang_cach)
gan_truoc_lambda = sorted(vat_can, key=lambda vc: vc["khoang_cach"])
print(gan_truoc_def == gan_truoc_lambda)    # True

nhan_doi = lambda x: x * 2                  # lambda cũng gán vào biến được, tuy ít gặp
print(nhan_doi(21))                         # 42

# %% [markdown]
# Sắp xong thì nhiều câu hỏi chỉ còn một bước: phần tử nhỏ nhất ở đầu, `k` phần tử lớn nhất là `k`
# phần tử đầu của list xếp giảm dần.

# %%
# 💻 Ví dụ: 5 giây xe chạy nhanh nhất
giay_toc_do = []
with open("data/obd.csv") as f:
    next(f)
    for dong in f:
        o = dong.split(",")
        giay_toc_do.append((float(o[0]), int(o[1])))

nhanh_nhat = sorted(giay_toc_do, key=lambda mau: mau[1], reverse=True)[:5]
print(nhanh_nhat)    # [(80.0, 65), (79.0, 64), (81.0, 63), (78.0, 62), (77.0, 61)]

# %% [markdown]
# Cả 5 giây đều nằm trong đoạn 77–81 s, lúc xe tăng tốc lên 65 km/h. `mau[1]` là tốc độ, vì mỗi phần tử
# là tuple `(giây, tốc độ)`.
#
# ### 🔍 Bài tập 3.1 — Đọc lambda và comprehension
#
# **Đầu vào:** đoạn code dưới đây. Bạn chỉ đọc, không cần chạy.
#
# ```python
# vat_can = [("coc", 5.2), ("xe_may", 1.1), ("nguoi", 3.0), ("bien_bao", 8.5)]
#
# a = sorted(vat_can, key=lambda vc: vc[1])[0][0]
# b = [ten for ten, kc in vat_can if kc < 5.0]
# c = sorted(vat_can, key=lambda vc: len(vc[0]), reverse=True)[0][0]
# d = {ten: kc * 100 for ten, kc in vat_can}["nguoi"]
# ```
#
# **Bạn viết:** điền dict `du_doan_3_1` giá trị của `a`, `b`, `c`, `d`.
#
# **Đầu ra:** dict `du_doan_3_1` có bốn khoá `"a"` đến `"d"`.
#
# **Ví dụ:** `sorted(vat_can, key=lambda vc: vc[1], reverse=True)[0][0]` là `"bien_bao"`: sắp theo
# khoảng cách giảm dần, phần tử đầu là `("bien_bao", 8.5)`, `[0]` của nó là tên.
#
# **Bộ chấm:** chạy đoạn code trên và so từng khoá.

# %%
du_doan_3_1 = {
    "a": None,    # TODO
    "b": None,    # TODO
    "c": None,    # TODO
    "d": None,    # TODO
}

# %%
kiem_tra_3_1(du_doan_3_1)

# %% [markdown]
# ### 🐞 Bài tập 3.2 — Sửa Merge Sort vật cản
#
# Hàm `sap_xep_vat_can(danh_sach)` sắp list vật cản theo `"khoang_cach"` tăng dần bằng Merge Sort, mỗi
# vật cản là một `dict` có khoá `"ten"` và `"khoang_cach"`. Bản dưới đây có hai lỗi trong `tron_vat_can`.
#
# **Đầu vào:** tham số `danh_sach` do bộ chấm tự truyền vào. Bạn không cần khai báo dữ liệu.
#
# **Bạn làm:** so `tron_vat_can` với hàm `tron` trong phần ví dụ từng dòng một. Dòng nào khác hoặc bị
# thiếu thì đối chiếu với các tính chất của Merge Sort và mục ⚠️ Lỗi hay gặp, rồi sửa ngay trong ô. Không
# dùng `sorted` hay `.sort()`.
#
# **Đầu ra:** list mới xếp tăng dần theo `"khoang_cach"`. Hai vật cản cùng khoảng cách giữ thứ tự cũ.
# List gốc không đổi.
#
# **Ví dụ:**
#
# | `danh_sach` (viết gọn tên: khoảng cách) | Kết quả đúng | Bản lỗi cho |
# |---|---|---|
# | `a: 5.0`, `b: 1.0`, `c: 3.0` | `b`, `c`, `a` | `b`, `a` (mất `c`) |
# | `xe: 2.0`, `coc: 2.0`, `nguoi: 0.5` | `nguoi`, `xe`, `coc` | chạy ô để xem |
#
# **Bộ chấm:** gọi hàm với 2 list trên, list rỗng, list 1 phần tử; kiểm tra list gốc không đổi, và trong
# `sap_xep_vat_can` không có `sorted`, `.sort()`.

# %%
def tron_vat_can(trai, phai):
    ket_qua = []
    i = 0
    j = 0
    while i < len(trai) and j < len(phai):
        if trai[i]["khoang_cach"] < phai[j]["khoang_cach"]:
            ket_qua.append(trai[i])
            i += 1
        else:
            ket_qua.append(phai[j])
            j += 1
    ket_qua.extend(trai[i:])
    return ket_qua


def sap_xep_vat_can(danh_sach):
    if len(danh_sach) <= 1:
        return danh_sach[:]
    giua = len(danh_sach) // 2
    trai = sap_xep_vat_can(danh_sach[:giua])
    phai = sap_xep_vat_can(danh_sach[giua:])
    return tron_vat_can(trai, phai)


thu(sap_xep_vat_can, [{"ten": "a", "khoang_cach": 5.0}, {"ten": "b", "khoang_cach": 1.0}, {"ten": "c", "khoang_cach": 3.0}])
thu(sap_xep_vat_can, [{"ten": "xe", "khoang_cach": 2.0}, {"ten": "coc", "khoang_cach": 2.0}, {"ten": "nguoi", "khoang_cach": 0.5}])

# %%
kiem_tra_3_2(sap_xep_vat_can)

# %% [markdown]
# ### 📡 Bài tập 3.3 — Năm lần phanh mạnh nhất
#
# `ax` là gia tốc dọc xe: dương khi tăng tốc, âm khi phanh. Phanh càng gấp thì `ax` càng âm.
#
# **Đầu vào:** file `data/imu.csv` (cột `thoi_gian_s,ax,ay,az,gx,gy,gz`, 50 mẫu mỗi giây). Bạn tự mở
# file. Biến kết quả đã khởi tạo sẵn là `None`.
#
# **Bạn viết:** đoạn code:
#
# 1. Đọc file, bỏ dòng tiêu đề, mỗi dòng lấy tuple `(thoi_gian_s, ax)`, cả hai đổi sang `float`.
# 2. Dùng `sorted(..., key=...)` sắp theo `ax` tăng dần, lấy 5 phần tử đầu. `key` viết bằng `def` hay
#    `lambda` đều được.
#
# **Đầu ra:** biến `phanh_manh_nhat`: list 5 tuple `(thoi_gian_s, ax)`, `ax` âm nhất đứng đầu.
#
# **Ví dụ:** với 4 mẫu `(10.0, 0.5)`, `(11.0, -2.1)`, `(12.0, -0.3)`, `(13.0, -6.8)` và lấy 2 phần tử
# đầu, kết quả là `[(13.0, -6.8), (11.0, -2.1)]`.
#
# **Bộ chấm:** so độ dài và từng tuple với kết quả tính từ chính file.

# %%
phanh_manh_nhat = None    # TODO

# ---------- Chỗ bạn viết ----------
# Khung cú pháp:
# cac_mau = []
# with open("data/imu.csv") as f:
#     next(f)
#     for dong in f:
#         ...


# %%
kiem_tra_3_3(phanh_manh_nhat)

# %% [markdown]
# Cả 5 mẫu đều nằm trong khoảng giây 113.5 đến 114.0, ngay sau lần phanh gấp lúc 113.1 khi vật cản chen
# vào trước xe.

# %% [markdown]
# ---
# ## Bài 4 — Tìm kiếm nhị phân
#
# Trò đoán số từ 1 đến 100, mỗi lần được bảo "lớn hơn" hay "nhỏ hơn". Cách nhanh nhất là luôn đoán số ở
# giữa khoảng còn lại: mỗi lần đoán bỏ được một nửa. Tìm kiếm nhị phân làm đúng như vậy trên một list
# đã sắp xếp: so với phần tử ở giữa, rồi bỏ hẳn nửa không thể chứa giá trị cần tìm.
#
# Thời lượng: khoảng 60 phút.
#
# #### 📖 Cú pháp
#
# | Cú pháp | Nghĩa | Ví dụ |
# |---|---|---|
# | `left, right = 0, len(ds) - 1` | khoảng còn phải tìm, tính cả hai đầu | ban đầu là cả list |
# | `while left <= right:` | còn ít nhất một phần tử chưa xét thì tìm tiếp | |
# | `mid = (left + right) // 2` | chỉ số ở giữa khoảng | `(0 + 6) // 2` → `3` |
# | `left = mid + 1` | giá trị cần tìm lớn hơn `ds[mid]`: bỏ nửa trái và cả `mid` | |
# | `right = mid - 1` | giá trị cần tìm nhỏ hơn `ds[mid]`: bỏ nửa phải và cả `mid` | |
#
# #### ⚠️ Lỗi hay gặp
#
# - Tìm nhị phân trên list chưa sắp vẫn chạy, không báo lỗi, chỉ trả lời sai.
# - `mid = (left + right) / 2` cho ra `float`, `ds[mid]` báo `TypeError`. Dùng `//`.
# - Viết `left = mid` thay vì `mid + 1` thì có lúc `left`, `right` không đổi nữa, vòng `while` chạy mãi.
# - Viết `while left < right` (thiếu dấu bằng) thì khi khoảng còn đúng một phần tử, phần tử đó không được
#   xét.

# %%
# 💻 Ví dụ: đoán số 73 trong khoảng 1 đến 100
so_bi_mat = 73
left, right = 1, 100
lan_doan = 0
while left <= right:
    doan = (left + right) // 2
    lan_doan += 1
    print(f"lan {lan_doan}: khoang {left}-{right}, doan {doan}")
    if doan == so_bi_mat:
        break
    elif doan < so_bi_mat:
        left = doan + 1          # số bí mật lớn hơn: bỏ nửa dưới
    else:
        right = doan - 1         # số bí mật nhỏ hơn: bỏ nửa trên

# %% [markdown]
# 6 lần đoán thay vì tối đa 100 lần nếu đoán lần lượt 1, 2, 3, ... Khoảng còn lại sau mỗi lần: 100, 50,
# 24, 12, 6, 3. Không số nào trong 1 đến 100 cần quá 7 lần, vì $2^7 = 128 \ge 100$.

# %%
# 💻 Ví dụ: có tồn tại trong list đã sắp không
def co_ton_tai(ds, x):
    left, right = 0, len(ds) - 1
    while left <= right:
        mid = (left + right) // 2
        if ds[mid] == x:
            return True
        elif ds[mid] < x:
            left = mid + 1           # x ở nửa phải
        else:
            right = mid - 1          # x ở nửa trái
    return False


moc_log = [100, 150, 200, 250, 300, 350, 400]
print(co_ton_tai(moc_log, 400))    # True
print(co_ton_tai(moc_log, 999))    # False

# %% [markdown]
# Vết chạy `co_ton_tai(moc_log, 400)`:
#
# | Bước | `left` | `right` | `mid` | `ds[mid]` | So với `400` | Việc |
# |---|---|---|---|---|---|---|
# | 1 | 0 | 6 | 3 | 250 | nhỏ hơn | bỏ nửa trái: `left = 4` |
# | 2 | 4 | 6 | 5 | 350 | nhỏ hơn | bỏ nửa trái: `left = 6` |
# | 3 | 6 | 6 | 6 | 400 | bằng | trả về `True` |
#
# Với `x = 999`, ba bước đầu giống hệt bảng trên, rồi `left = 7 > right = 6`, vòng `while` dừng, trả về
# `False`.

# %%
# 💻 Ví dụ: tìm nhị phân trên list chưa sắp
lon_xon = [300, 100, 400, 150, 200]
print(100 in lon_xon, co_ton_tai(lon_xon, 100))    # True False

# %% [markdown]
# `100` có trong list, nhưng bước đầu so với `400` ở giữa, thấy `100` nhỏ hơn nên bỏ nửa phải; bước hai
# so với `300`, lại bỏ nửa phải, hết chỗ tìm. Thuật toán chỉ đúng khi list đã sắp.

# %%
# 💻 Ví dụ: tối đa bao nhiêu bước
for n in [7, 100, 1000, 3601, 1000000]:
    so_buoc = 0
    while 2 ** so_buoc <= n:     # mỗi bước loại một nửa: sau so_buoc bước còn n / 2**so_buoc phần tử
        so_buoc += 1
    print(n, "phan tu: toi da", so_buoc, "buoc")

# %% [markdown]
# Mỗi bước bỏ một nửa, nên số bước là số lần chia đôi `n` cho tới khi còn 1, khoảng $\log_2 n$, viết là
# `O(log n)`. Một triệu phần tử chỉ cần tối đa 20 bước. Log LiDAR 3601 mốc cần tối đa 12 bước, so với
# 2263 lần so sánh khi tìm tuyến tính mốc phanh gấp ở Bài 1.

# %% [markdown]
# ### 📝 Bài tập 4.1 — Vết chạy tìm nhị phân
#
# **Đầu vào:** hàm `co_ton_tai` ở ví dụ trên và lời gọi `co_ton_tai(moc_log, 175)`, với
# `moc_log = [100, 150, 200, 250, 300, 350, 400]`. Bạn chỉ đọc, không cần chạy.
#
# **Bạn viết:** lần theo vòng `while` như bảng vết chạy của `co_ton_tai(moc_log, 400)`, rồi gán:
#
# - `vet_4_1`: list các tuple `(left, right, mid)`, mỗi tuple ứng với một lần vòng `while` chạy, ghi giá
#   trị sau khi tính `mid`.
# - `ket_qua_4_1`: giá trị hàm trả về.
#
# **Đầu ra:** `vet_4_1` (list tuple 3 số nguyên), `ket_qua_4_1` (`True` hoặc `False`).
#
# **Ví dụ:** với `co_ton_tai(moc_log, 400)`, `vet_4_1` là `[(0, 6, 3), (4, 6, 5), (6, 6, 6)]` và
# `ket_qua_4_1` là `True`, đúng như bảng ở trên.
#
# **Bộ chấm:** so hai biến.

# %%
vet_4_1 = None        # TODO
ket_qua_4_1 = None    # TODO

# %%
kiem_tra_4_1(vet_4_1, ket_qua_4_1)

# %% [markdown]
# ### 🧪 Bài tập 4.2 — Tìm đầu vào làm hàm sai
#
# Hàm `co_ton_tai_loi` dưới đây khác `co_ton_tai` đúng một ký tự. Với `moc_log` và `x = 250` nó vẫn trả
# `True`, nên nhìn qua tưởng là đúng.
#
# ```python
# def co_ton_tai_loi(ds, x):
#     left, right = 0, len(ds) - 1
#     while left < right:
#         mid = (left + right) // 2
#         if ds[mid] == x:
#             return True
#         elif ds[mid] < x:
#             left = mid + 1
#         else:
#             right = mid - 1
#     return False
# ```
#
# **Đầu vào:** hàm trên. Bạn chỉ đọc. Bộ chấm có sẵn đúng hàm này.
#
# **Bạn viết:** tìm một list `ds_lam_sai` đã sắp tăng dần và một giá trị `x_lam_sai` có trong list đó,
# sao cho `co_ton_tai_loi(ds_lam_sai, x_lam_sai)` trả `False`. Gợi ý: xem dòng `while` khác gì, rồi
# nghĩ xem khi `left == right` thì chuyện gì xảy ra. List càng ngắn càng dễ lần theo.
#
# **Đầu ra:** hai biến `ds_lam_sai` (list), `x_lam_sai`.
#
# **Ví dụ:** `ds_lam_sai = [100, 150, 200, 250, 300, 350, 400]`, `x_lam_sai = 250` không đạt, vì
# hàm tìm thấy `250` ngay ở bước đầu và trả `True`.
#
# **Bộ chấm:** kiểm tra list đã sắp, `x_lam_sai` có trong list, và hàm lỗi trả `False`.

# %%
ds_lam_sai = None    # TODO
x_lam_sai = None     # TODO

# %%
kiem_tra_4_2(ds_lam_sai, x_lam_sai)

# %% [markdown]
# ### 🐞 Bài tập 4.3 — Sửa hàm tìm nhị phân
#
# Hàm `tim_nhi_phan(ds, x)` phải trả về chỉ số của `x` trong list đã sắp `ds`, không có thì `-1`. Bản
# dưới đây có hai lỗi: một lỗi làm hàm báo lỗi ngay lần gọi đầu, một lỗi giống hệt hàm ở bài 4.2.
#
# **Đầu vào:** tham số `ds` (list đã sắp tăng dần) và `x` do bộ chấm tự truyền vào. Bạn không cần khai báo
# dữ liệu.
#
# **Bạn làm:** chạy ô, đọc tên lỗi mà các dòng `thu(...)` in ra, sửa lỗi thứ nhất. Chạy lại, so kết quả
# với bảng ví dụ để thấy lỗi thứ hai, sửa nốt. Sửa ngay trong ô.
#
# **Đầu ra:** số `int`: chỉ số của `x`, hoặc `-1`.
#
# **Ví dụ:**
#
# | Lời gọi | Kết quả đúng |
# |---|---|
# | `tim_nhi_phan([100, 150, 200, 250, 300, 350, 400], 250)` | `3` |
# | `tim_nhi_phan([100, 150, 200, 250, 300, 350, 400], 400)` | `6` |
# | `tim_nhi_phan([100, 150, 200, 250, 300, 350, 400], 999)` | `-1` |
# | `tim_nhi_phan([100], 100)` | `0` |
# | `tim_nhi_phan([], 5)` | `-1` |
#
# **Bộ chấm:** gọi hàm 6 lần (thêm phần tử đầu list), rồi tìm trong một list 1000 phần tử và đếm số lần
# so sánh: tìm tuyến tính phải so hơn 700 lần nên không đạt, tìm nhị phân chỉ cần dưới 40.

# %%
def tim_nhi_phan(ds, x):
    left, right = 0, len(ds) - 1
    while left < right:
        mid = (left + right) / 2
        if ds[mid] == x:
            return mid
        elif ds[mid] < x:
            left = mid + 1
        else:
            right = mid - 1
    return -1


thu(tim_nhi_phan, [100, 150, 200, 250, 300, 350, 400], 250)
thu(tim_nhi_phan, [100, 150, 200, 250, 300, 350, 400], 400)
thu(tim_nhi_phan, [100], 100)

# %%
kiem_tra_4_3(tim_nhi_phan)

# %% [markdown]
# ### 📡 Bài tập 4.4 — Khoảng cách lúc ECU báo lỗi
#
# Ngay sau lần phanh gấp, ECU báo mã `C0035` (cảm biến tốc độ bánh trước trái) ba lần. Muốn biết lúc đó
# xe còn cách vật cản bao xa thì phải tìm ba mốc này trong log LiDAR. Log thời gian đã sắp tăng dần, nên
# dùng được tìm nhị phân.
#
# **Đầu vào:** hai file, bạn tự mở:
#
# - `data/khoang_cach_truoc.csv` (cột `thoi_gian_s,khoang_cach_cm`).
# - `data/ma_loi.csv` (cột `thoi_gian_s,ma_loi`, 15 dòng).
#
# Biến kết quả đã khởi tạo sẵn là `None`.
#
# **Bạn viết:** đoạn code:
#
# 1. Đọc `khoang_cach_truoc.csv` thành hai list cùng thứ tự: `moc` (thời gian, `float`) và `kc_cm` (ô
#    khoảng cách, để nguyên chuỗi). Dòng thứ `i` của file nằm ở chỉ số `i` của cả hai list.
# 2. Đọc `ma_loi.csv`. Với mỗi dòng có mã `"C0035"`: đổi thời gian sang `float`, dùng `tim_nhi_phan`
#    của bài 4.3 tìm chỉ số `i` của mốc đó trong `moc`, lấy `kc_cm[i]`, đổi sang `float` rồi chia 100 để
#    ra mét, `append` vào `kc_luc_bao_loi`.
#
# **Đầu ra:** biến `kc_luc_bao_loi`: list số `float` (mét), theo thứ tự các dòng trong `ma_loi.csv`.
#
# **Ví dụ:** dòng `113.20,C0035` trong `ma_loi.csv`. Mốc `113.2` nằm ở chỉ số `2264` của `moc`, ô
# `kc_cm[2264]` là `"578.4"`, nên phần tử đầu của `kc_luc_bao_loi` là `5.784`.
#
# **Bộ chấm:** so độ dài và từng phần tử với kết quả tính từ chính hai file.

# %%
kc_luc_bao_loi = None    # TODO

# ---------- Chỗ bạn viết ----------
# Khung cú pháp:
# moc = []
# kc_cm = []
# with open("data/khoang_cach_truoc.csv") as f:
#     ...
# kc_luc_bao_loi = []
# with open("data/ma_loi.csv") as f:
#     next(f)
#     for dong in f:
#         ...


# %%
kiem_tra_4_4(kc_luc_bao_loi)

# %% [markdown]
# Ba lần báo lỗi ứng với lúc xe vừa phanh (còn gần 5.8 m), đang trượt tới (2.1 m), và đã dừng cách vật
# cản khoảng 1.5 m.

# %% [markdown]
# ---
# ## Bài 5 — Bảng băm (Hash Table)
#
# Ở Bài 1, `x in set` nhanh hơn `x in list` hàng nghìn lần. `list` so `x` lần lượt với từng phần tử.
# `set` và `dict` tính ra chỗ cất của mỗi khoá bằng một hàm, gọi là **hàm băm** (hash function),
# rồi tới thẳng chỗ đó.
#
# Bảng băm tự làm gồm:
#
# - một list có `n` **ngăn**, mỗi ngăn là một list nhỏ chứa các cặp `(khoa, gia_tri)`;
# - một hàm băm biến khoá thành số thứ tự ngăn, từ `0` đến `n - 1`.
#
# Thêm hay tìm một khoá: tính số ngăn, rồi chỉ xét các cặp trong ngăn đó.
#
# Thời lượng: khoảng 45 phút, dự án thêm khoảng 45 phút.
#
# #### 📖 Cú pháp
#
# | Cú pháp | Nghĩa | Ví dụ |
# |---|---|---|
# | `[[] for _ in range(n)]` | list gồm `n` list rỗng **riêng biệt**. `_` là tên biến bình thường, đặt vậy để báo không dùng tới | `[[] for _ in range(4)]` → `[[], [], [], []]` |
# | `ord(ky_tu)` | mã số của một ký tự (đã gặp ở mã hoá Caesar) | `ord("P")` → `80` |
# | `tong % n` | số dư khi chia cho `n`, luôn trong khoảng `0` đến `n - 1` | `277 % 4` → `1` |
# | `for i, (k, v) in enumerate(ngan):` | duyệt các cặp trong ngăn, có cả vị trí `i` để ghi đè hoặc xoá | `ngan[i] = (khoa, gia_tri_moi)` |
# | `ngan.pop(i)` | bỏ phần tử ở vị trí `i` khỏi list | xoá một cặp khỏi ngăn |
#
# #### ⚠️ Lỗi hay gặp
#
# - `[[]] * 4` tạo 4 ô cùng trỏ vào một list. Thêm vào ngăn 0 thì cả 4 ngăn cùng thấy. Dùng
#   `[[] for _ in range(4)]`.
# - Hàm băm quên `% n` thì số ngăn vượt quá độ dài bảng, báo `IndexError`.
# - Coi mỗi ngăn chỉ chứa một giá trị: hai khoá khác nhau rơi vào cùng ngăn (gọi là **xung đột**,
#   collision) thì khoá sau đè mất khoá trước.
# - `insert` một khoá đã có mà không kiểm tra trước thì ngăn có hai cặp cùng khoá. Phải ghi đè cặp cũ.

# %%
# 💻 Ví dụ: hàm băm tổng mã ký tự
def ham_bam(khoa, n):
    tong = 0
    for ky_tu in khoa:
        tong += ord(ky_tu)
    return tong % n


for ma in ["P0113", "C0035", "U0121", "P0562"]:
    print(ma, "-> ngan", ham_bam(ma, 4), "trong 4 ngan, ngan", ham_bam(ma, 16), "trong 16 ngan")

# %% [markdown]
# Cùng một khoá luôn ra cùng một số ngăn, nên lần sau tìm lại sẽ tới đúng chỗ. Với 4 ngăn, ba mã `P0113`,
# `U0121`, `P0562` cùng rơi vào ngăn 1. Với 16 ngăn thì mỗi mã một ngăn. Bảng càng nhiều ngăn thì càng
# ít xung đột.

# %%
# 💻 Ví dụ: bảng 4 ngăn, cố ý để xung đột
bang = [[] for _ in range(4)]

for khoa, gia_tri in [("P0113", 4), ("C0035", 3), ("U0121", 2)]:
    so_ngan = ham_bam(khoa, 4)
    bang[so_ngan].append((khoa, gia_tri))

print(bang)    # [[], [('P0113', 4), ('U0121', 2)], [], [('C0035', 3)]]

# %% [markdown]
# Vết chạy:
#
# | Khoá | `ham_bam(khoa, 4)` | Ngăn sau khi thêm |
# |---|---|---|
# | `"P0113"` | 1 | ngăn 1: `[("P0113", 4)]` |
# | `"C0035"` | 3 | ngăn 3: `[("C0035", 3)]` |
# | `"U0121"` | 1 | ngăn 1: `[("P0113", 4), ("U0121", 2)]`, xung đột, nối thêm vào cuối ngăn |
#
# Ngăn là một list nên giữ được cả hai khoá. Cách xử lý xung đột này gọi là **chaining**. Tìm
# `"U0121"` thì vào ngăn 1, xét từng cặp cho tới khi gặp đúng khoá.

# %%
# 💻 Ví dụ: [[]] * 4 dùng chung một list
sai = [[]] * 4
sai[0].append(("P0113", 4))
print(sai)    # cả 4 ngăn đều có ('P0113', 4)

# %% [markdown]
# Cả 4 phần tử của `sai` là cùng một list. `[[] for _ in range(4)]` chạy `[]` bốn lần, tạo bốn list
# khác nhau.

# %%
# 💻 Ví dụ: bảng băm nhỏ có insert và get
class BangBamNho:
    def __init__(self, kich_thuoc=4):
        self.kich_thuoc = kich_thuoc
        self.bang = [[] for _ in range(kich_thuoc)]

    def _bam(self, khoa):
        tong = 0
        for ky_tu in khoa:
            tong += ord(ky_tu)
        return tong % self.kich_thuoc

    def insert(self, khoa, gia_tri):
        ngan = self.bang[self._bam(khoa)]
        for i, (k, v) in enumerate(ngan):
            if k == khoa:
                ngan[i] = (khoa, gia_tri)    # khoá đã có: ghi đè
                return
        ngan.append((khoa, gia_tri))         # khoá mới: thêm vào ngăn

    def get(self, khoa):
        ngan = self.bang[self._bam(khoa)]
        for k, v in ngan:
            if k == khoa:
                return v
        return None


bb = BangBamNho()
bb.insert("camera", 2)
bb.insert("dong_co", 5)
bb.insert("camera", 99)        # ghi đè, không tạo cặp thứ hai
print(bb.get("camera"))        # 99
print(bb.get("dong_co"))       # 5
print(bb.get("gps"))           # None
print(bb.bang)

# %% [markdown]
# `_bam` có dấu `_` ở đầu tên: quy ước báo đây là phương thức dùng bên trong class, nơi khác không gọi
# tới. `"camera"` và `"dong_co"` cùng rơi vào ngăn 1, `get` vẫn trả đúng giá trị của từng khoá.
#
# Tính chất của bảng băm:
#
# 1. `insert`, `get` chỉ xét một ngăn. Ngăn ngắn thì gần như không phụ thuộc số khoá, `O(1)`.
# 2. Bảng chỉ có 1 ngăn thì mọi khoá dồn vào đó, `get` phải xét từng cặp như list, tụt về `O(n)`.
# 3. Cùng một khoá phải luôn ra cùng một số ngăn. Vì thế khoá của `dict` không được là thứ có thể thay
#    đổi nội dung như `list`.

# %%
# 💻 Ví dụ: bảng 1 ngăn
bb_mot_ngan = BangBamNho(kich_thuoc=1)
for ma in ["P0113", "C0035", "U0121", "P0562"]:
    bb_mot_ngan.insert(ma, 0)
print([len(ngan) for ngan in bb_mot_ngan.bang])    # [4] - mọi khoá chung một ngăn
print(bb_mot_ngan.get("C0035"))                     # 0 - vẫn đúng, chỉ chậm hơn

# %%
# 💻 Ví dụ: list không làm khoá dict được
try:
    d = {[1, 2]: "a"}
except TypeError as loi:
    print("TypeError:", loi)

# %% [markdown]
# Có những hàm được gọi lúc với 2 số, lúc với 10 số, lúc kèm vài tuỳ chọn có tên. Python có hai cú pháp
# để một hàm nhận số tham số không cố định.
#
# #### 📖 Đọc được
#
# | Cú pháp | Nghĩa | Ví dụ |
# |---|---|---|
# | `def f(*args):` | gom mọi tham số không tên khi gọi vào một tuple tên `args` | `f(4, 3, 2)` thì `args` là `(4, 3, 2)` |
# | `def f(**kwargs):` | gom mọi tham số có tên khi gọi vào một dict tên `kwargs` | `f(toc_do=40, pin=80)` thì `kwargs` là `{"toc_do": 40, "pin": 80}` |
# | `def f(a, *args, **kwargs):` | dùng chung được: tham số thường trước, rồi `*args`, rồi `**kwargs` | |
#
# Tên `args`, `kwargs` chỉ là quy ước, Python chỉ nhìn dấu `*` và `**`. Các tên khác như `*cac_so`,
# `**tuy_chon` cũng chạy y như vậy.

# %%
# 💻 Ví dụ: *args gom tham số không tên thành tuple
def tong_quang_duong_nhieu_doan(*cac_doan):
    print("cac_doan =", cac_doan)
    return sum(cac_doan)


print(tong_quang_duong_nhieu_doan(120, 300, 80))    # cac_doan = (120, 300, 80), rồi 500
print(tong_quang_duong_nhieu_doan(50))              # cac_doan = (50,), rồi 50

# %%
# 💻 Ví dụ: **kwargs gom tham số có tên thành dict
def in_cau_hinh(ten_xe, **cau_hinh):
    print(ten_xe, cau_hinh)
    for khoa, gia_tri in cau_hinh.items():
        print("  ", khoa, "=", gia_tri)


in_cau_hinh("30A-999", toc_do_toi_da=60, che_do="eco")

# %% [markdown]
# `"30A-999"` vào tham số thường `ten_xe`. Hai tham số có tên còn lại không khớp tham số nào, nên được gom
# vào dict `cau_hinh`. Vì `cau_hinh` là dict, đọc nó bằng `.items()`, `.get()` như mọi dict khác.
#
# ### 🔍 Bài tập 5.1 — Đọc *args và **kwargs
#
# **Đầu vào:** đoạn code dưới đây, dùng `BangBamNho` ở ví dụ trên. Bạn chỉ đọc, không cần chạy.
#
# ```python
# def thong_ke(*cac_so, **tuy_chon):
#     ket_qua = sum(cac_so)
#     if tuy_chon.get("trung_binh"):
#         ket_qua = ket_qua / len(cac_so)
#     return round(ket_qua, tuy_chon.get("lam_tron", 2))
#
#
# def tao_bang(kich_thuoc=4, **cac_cap):
#     bb = BangBamNho(kich_thuoc)
#     for khoa, gia_tri in cac_cap.items():
#         bb.insert(khoa, gia_tri)
#     return bb
#
#
# a = thong_ke(4, 3, 2)
# b = thong_ke(4, 3, 2, trung_binh=True)
# c = thong_ke(10, 3, trung_binh=True, lam_tron=1)
# bb = tao_bang(P0113=4, C0035=3, U0121=2)
# d = [len(ngan) for ngan in bb.bang]
# e = bb.get("U0121")
# ```
#
# **Bạn viết:** điền dict `du_doan_5_1` giá trị của `a` đến `e`.
#
# **Đầu ra:** dict `du_doan_5_1` có năm khoá `"a"` đến `"e"`.
#
# **Ví dụ:** `thong_ke(1, 2, 2, trung_binh=True)`: `cac_so` là `(1, 2, 2)`, `tuy_chon` là
# `{"trung_binh": True}`. Tổng `5`, chia `3` được `1.666...`, `tuy_chon` không có `"lam_tron"` nên làm
# tròn 2 chữ số, ra `1.67`.
#
# **Bộ chấm:** chạy đoạn code trên và so từng khoá. Với `d`, nhớ lại ví dụ hàm băm: ba mã này rơi vào
# ngăn nào trong 4 ngăn.

# %%
du_doan_5_1 = {
    "a": None,    # TODO
    "b": None,    # TODO
    "c": None,    # TODO
    "d": None,    # TODO
    "e": None,    # TODO
}

# %%
kiem_tra_5_1(du_doan_5_1)

# %% [markdown]
# ---
# ## Dự án tuần 5 — Bảng băm
#
# Phần 1 sửa một class `BangBam` đang có lỗi. Phần 2 dùng chính class đó đếm mã lỗi của chuyến xe.
#
# #### 🐞 Phần 1 — Sửa class BangBam
#
# Class `BangBam` dưới đây cùng khuôn với `BangBamNho`, thêm phương thức `delete`. Nó chạy được, nhưng có
# ba lỗi nằm ở ba phương thức khác nhau. Không dùng `dict` để sửa.
#
# **Đầu vào:** bộ chấm tự tạo `BangBam(...)` và gọi phương thức. Bạn không cần tạo object.
#
# **Bạn làm:** đọc từng phương thức, đối chiếu với yêu cầu dưới đây và với `BangBamNho`. Chạy ô, so ba
# dòng in ra ở cuối với bảng ví dụ để xem phương thức nào sai, rồi sửa ngay trong ô.
#
# - `__init__(self, kich_thuoc=16)`: `self.bang` gồm `kich_thuoc` ngăn rỗng riêng biệt.
# - `_bam(self, khoa)`: tổng mã ký tự của `khoa`, chia lấy dư cho `kich_thuoc`.
# - `insert(self, khoa, gia_tri)`: khoá đã có trong ngăn thì ghi đè giá trị, chưa có thì thêm cặp mới.
# - `get(self, khoa)`: trả về giá trị của `khoa`, không có thì `None`.
# - `delete(self, khoa)`: bỏ cặp có `khoa` khỏi ngăn, trả về `True`. Không có `khoa` thì trả về `False`.
#
# **Đầu ra:** giá trị các phương thức trả về.
#
# **Ví dụ:**
#
# | Lời gọi | Kết quả đúng |
# |---|---|
# | `bb = BangBam()`, `bb.insert("a", 1)`, `bb.get("a")` | `1` |
# | `BangBam().get("khong_ton_tai")` | `None` |
# | `bb.insert("x", 1)`, `bb.insert("x", 2)`, `bb.get("x")` | `2` |
# | `bb.insert("y", 5)`, `bb.delete("y")`, `bb.get("y")` | `True`, `None` |
# | `BangBam().delete("khong_ton_tai")` | `False` |
# | `bb = BangBam(kich_thuoc=1)`, insert `"a"` 1 và `"b"` 2, `bb.get("a")`, `bb.get("b")` | `1`, `2` |
# | `len(BangBam(kich_thuoc=8).bang)` | `8` |
# | `bb = BangBam()`, `bb.insert("a", 1)`, số ngăn khác rỗng | `1` |
#
# **Bộ chấm:** 8 kịch bản, đúng như bảng trên.

# %%
class BangBam:
    def __init__(self, kich_thuoc=16):
        self.kich_thuoc = kich_thuoc
        self.bang = [[]] * kich_thuoc

    def _bam(self, khoa):
        tong = 0
        for ky_tu in khoa:
            tong += ord(ky_tu)
        return tong % self.kich_thuoc

    def insert(self, khoa, gia_tri):
        ngan = self.bang[self._bam(khoa)]
        ngan.append((khoa, gia_tri))

    def get(self, khoa):
        for k, v in self.bang[self._bam(khoa)]:
            if k == khoa:
                return v
        return None

    def delete(self, khoa):
        ngan = self.bang[self._bam(khoa)]
        for i, (k, v) in enumerate(ngan):
            if k == khoa:
                ngan.pop(i)
                break
        return True


bb_thu = BangBam()
bb_thu.insert("x", 1)
bb_thu.insert("x", 2)
thu(bb_thu.get, "x")
thu(bb_thu.delete, "khong_ton_tai")
print("so ngan khac rong:", len([ngan for ngan in bb_thu.bang if len(ngan) > 0]))

# %%
kiem_tra_du_an(BangBam)

# %% [markdown]
# #### 📡 Phần 2 — Đếm mã lỗi của chuyến xe
#
# **Đầu vào:** file `data/ma_loi.csv` (cột `thoi_gian_s,ma_loi`, 15 dòng), bạn tự mở; class `BangBam`
# đã sửa ở phần 1. Biến kết quả đã khởi tạo sẵn là `None`.
#
# **Bạn viết:** đoạn code tạo một `BangBam`, đọc từng dòng của file (bỏ tiêu đề), và với mỗi mã lỗi:
# lấy số đếm hiện tại bằng `get`. Chưa có (`None`) thì `insert` mã đó với `1`, có rồi thì `insert` lại
# với số đếm cộng 1. Không dùng `dict`.
#
# **Đầu ra:** biến `dem_ma_loi`: object `BangBam`, khoá là mã lỗi, giá trị là số lần ECU báo mã đó.
#
# **Ví dụ:** ba dòng `3.40,P0113`, `21.80,P0113`, `113.20,C0035` cho `dem_ma_loi.get("P0113")` là `2`,
# `dem_ma_loi.get("C0035")` là `1`, `dem_ma_loi.get("P9999")` là `None`.
#
# **Bộ chấm:** kiểm tra `dem_ma_loi` là object `BangBam`, gọi `get` với cả bốn mã trong file và một mã
# không có.

# %%
dem_ma_loi = None    # TODO

# ---------- Chỗ bạn viết ----------
# Khung cú pháp:
# dem_ma_loi = BangBam()
# with open("data/ma_loi.csv") as f:
#     next(f)
#     for dong in f:
#         ma = ...
#         so_cu = dem_ma_loi.get(ma)
#         ...


# %%
kiem_tra_du_an_2(dem_ma_loi)

# %% [markdown]
# Số lần báo của từng mã lỗi, đọc từ bảng băm của bạn.

# %%
from tests.tien_ich_du_lieu import ve_dem_ma_loi

ve_dem_ma_loi(dem_ma_loi, ["P0113", "C0035", "U0121", "P0562"])

# %% [markdown]
# ---
# ## Tổng kết tuần 5
#
# Chạy ô dưới để kiểm tra toàn bộ bài trong tuần.

# %%
ket_qua = [
    kiem_tra_1_1(big_o),
    kiem_tra_1_2(tim_tuyen_tinh),
    kiem_tra_1_3(loai_trung),
    kiem_tra_2_1(cac_loi_goi, cac_gia_tri_tra_ve),
    kiem_tra_2_2(du_doan_2_2),
    kiem_tra_2_3(dem_canh_bao),
    kiem_tra_3_1(du_doan_3_1),
    kiem_tra_3_2(sap_xep_vat_can),
    kiem_tra_3_3(phanh_manh_nhat),
    kiem_tra_4_1(vet_4_1, ket_qua_4_1),
    kiem_tra_4_2(ds_lam_sai, x_lam_sai),
    kiem_tra_4_3(tim_nhi_phan),
    kiem_tra_4_4(kc_luc_bao_loi),
    kiem_tra_5_1(du_doan_5_1),
    kiem_tra_du_an(BangBam),
    kiem_tra_du_an_2(dem_ma_loi),
]

print(f"\nTONG KET TUAN 5: {sum(ket_qua)}/{len(ket_qua)} bai dat.")

# %% [markdown]
# ### Lưu bài và nộp bài
#
# Bản mở từ link là bản của repo, không lưu được bài làm. Vào
# `File > Save a copy in Drive` ngay từ đầu rồi làm trên bản trong Drive. Đóng tab khi
# chưa lưu thì bài làm trong phiên này mất.
#
# Để nộp bài:
#
# 1. Dùng repo bạn đã tạo từ template (chưa có thì tạo tại
#    https://github.com/dongthethang2k15kkk/15-weeks-of-military-training/generate, nên chọn
#    Private).
# 2. Ở bản trong Drive, vào `File > Save a copy in GitHub` (dòng này chỉ có trên bản
#    trong Drive), chọn repo của bạn, đường dẫn `week5/week_5.ipynb`, ghi commit
#    message dạng `week5: hoan thanh bai tap`.
# 3. Mở tab Actions của repo: dấu xanh là mọi bài đạt, dấu đỏ là còn bài sai.
