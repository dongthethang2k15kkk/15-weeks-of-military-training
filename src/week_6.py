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
# [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/dongthethang2k15kkk/15-weeks-of-military-training/blob/main/week6/week_6.ipynb)
#
# # Tuần 6 — Cây, đồ thị và quy hoạch động
#
# **Mục tiêu sau tuần này, bạn phải làm được:**
#
# 1. Đọc một cây tìm kiếm nhị phân (BST): biết nút nào nằm ở đâu sau mỗi lần chèn, chiều cao cây, thứ tự duyệt.
# 2. Đọc một đồ thị danh sách kề và lần theo DFS: thứ tự thăm các đỉnh, vì sao phải đánh dấu đỉnh đã đi qua.
# 3. Nhận ra vì sao một hàm đệ quy lặp mãi hoặc chạy chậm, rồi sửa bằng `da_tham` hay `cache` dùng chung.
# 4. Đọc hiểu `@lru_cache` và duyệt rộng (BFS) bằng `deque` khi gặp trong code.
#
# **Quy tắc:** không sửa nội dung các ô kiểm tra. Chỉ viết code vào chỗ có `# TODO`
# hoặc chỗ được đánh dấu là chỗ viết của bạn.

# %%
# Ô thiết lập - chạy đầu tiên, mỗi lần mở notebook.
import os
import sys
import urllib.request

REPO_RAW = "https://raw.githubusercontent.com/dongthethang2k15kkk/15-weeks-of-military-training/main"

# File của tuần này. Trên Colab luôn tải lại file bộ chấm, vì bản cũ của tuần trước có thể còn trong máy ảo.
FILE_TESTS = ("runner.py", "test_week6.py", "tien_ich_du_lieu.py")
FILE_DATA = ("obd.csv", "ma_loi.csv")

# Mở notebook từ thư mục week6/ trên máy: lùi ra thư mục gốc, nơi có sẵn tests/.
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

from tests.test_week6 import (
    kiem_tra_1_1,
    kiem_tra_1_2,
    kiem_tra_1_3,
    kiem_tra_1_4,
    kiem_tra_1_5,
    kiem_tra_2_1,
    kiem_tra_2_2,
    kiem_tra_2_3,
    kiem_tra_2_4,
    kiem_tra_3_1,
    kiem_tra_3_2,
    kiem_tra_3_3,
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
# Ký hiệu đầu tên bài cho biết bạn phải làm gì:
#
# | Ký hiệu | Bạn làm |
# |---|---|
# | 🔍 Đọc và đoán | đọc đoạn code trong đề, ghi ra kết quả nó sẽ cho |
# | 📝 Vết chạy | lần theo code bằng tay, ghi lại giá trị các biến qua từng bước |
# | 🐞 Sửa lỗi | ô code có sẵn một hàm chạy được nhưng sai ở vài trường hợp, tìm chỗ sai và sửa ngay trong ô đó |
# | 🧪 Tìm đầu vào | nghĩ ra dữ liệu làm cho kết quả đúng như đề yêu cầu |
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
# ## Bài 1 — Cây và cây tìm kiếm nhị phân
#
# Cây là cấu trúc phân cấp: một nút gốc ở trên cùng, mỗi nút có thể có các nút con, nút không có con gọi
# là lá. Nhiều thứ trong xe có dạng cây: cây quyết định "có vật cản thì phanh, không thì đi tiếp", thư
# mục chứa file log, cấu trúc phân loại mã lỗi.
#
# Thời lượng: khoảng 90 phút.
#
# #### 📖 Cú pháp
#
# | Cú pháp | Nghĩa | Ví dụ |
# |---|---|---|
# | `self.trai = None`, `self.phai = None` | một nút có hai ô trỏ tới nút con, `None` là chưa có con | `nut.trai = nut_con` |
# | `if goc is None:` | cây rỗng, điều kiện dừng của hàm đệ quy trên cây | `if goc is None: return 0` |
# | `goc.trai = chen_vd(goc.trai, x)` | gọi đệ quy chèn vào nhánh trái và gán lại kết quả vào `goc.trai`, để nút mới được nối vào cây | |
# | `ham(goc.trai)`, `ham(goc.phai)` | xử lý hai nhánh con bằng hai lời gọi đệ quy | `chieu_cao(goc.trai)` |
# | `max(a, b)` | số lớn hơn trong hai số | `1 + max(cao_trai, cao_phai)` |
# | `while nut.trai is not None:` | đi xuống nhánh trái cho tới nút cuối cùng | tìm nút nhỏ nhất |
#
# #### ⚠️ Lỗi hay gặp
#
# - Gọi `chen_vd(goc.phai, x)` mà không gán kết quả lại vào `goc.phai`: nút mới được tạo ở lớp dưới rồi
#   bị bỏ đi, cây không có thêm gì.
# - Quên `return goc` ở cuối: lớp gọi nhận `None` và nhánh bị cắt.
# - Đọc `goc.trai.gia_tri` khi `goc.trai` là `None` báo `AttributeError: 'NoneType' object has no
#   attribute 'gia_tri'`. Kiểm tra `is None` trước.
# - Giá trị trùng với nút đang xét thì rẽ phải (quy ước: nhỏ hơn rẽ trái, lớn hơn hoặc bằng rẽ phải). Viết
#   `<=` ở điều kiện rẽ trái thì giá trị trùng đi sang trái, kết quả khác nhưng vẫn là một BST hợp lệ, chỉ
#   không khớp với bộ chấm.

# %%
# 💻 Ví dụ: một cây quyết định
class NutQuyetDinh:
    def __init__(self, cau_hoi, nhanh_dung=None, nhanh_sai=None):
        self.cau_hoi = cau_hoi
        self.nhanh_dung = nhanh_dung
        self.nhanh_sai = nhanh_sai


nut_vat_can = NutQuyetDinh("Co vat can phia truoc khong?", "Phanh khan cap", "Duy tri toc do")
goc_lech_lan = NutQuyetDinh("Xe co dang lech lan khong?", "Danh lai tranh vat can", nut_vat_can)

print("Goc:", goc_lech_lan.cau_hoi)
print("  neu dung:", goc_lech_lan.nhanh_dung)
print("  neu sai, hoi tiep:", goc_lech_lan.nhanh_sai.cau_hoi)

# %% [markdown]
# `goc_lech_lan` là gốc, `nut_vat_can` là nút con của nó, và ba câu trả lời là lá. Cây này không có quy tắc
# sắp xếp nào: hai nhánh chỉ là "đúng" và "sai".
#
# Cây tìm kiếm nhị phân (BST) thêm quy tắc sắp xếp. Mỗi nút có tối đa hai nút con, trái và phải. Với mọi
# nút, mọi giá trị ở nhánh trái nhỏ hơn nó, mọi giá trị ở nhánh phải lớn hơn hoặc bằng nó. Dựng tay một
# BST từ ba giá trị `8`, `3`, `10`:

# %%
# 💻 Ví dụ: dựng tay BST từ 8, 3, 10
class NutMinhHoa:
    def __init__(self, gia_tri):
        self.gia_tri = gia_tri
        self.trai = None
        self.phai = None


goc_vd = NutMinhHoa(8)
goc_vd.trai = NutMinhHoa(3)     # 3 < 8 nên nằm bên trái
goc_vd.phai = NutMinhHoa(10)    # 10 >= 8 nên nằm bên phải

print(goc_vd.gia_tri, goc_vd.trai.gia_tri, goc_vd.phai.gia_tri)    # 8 3 10

# %% [markdown]
# Tính chất của BST:
#
# 1. Quy tắc đúng ở mọi tầng, không chỉ ở gốc: với mọi nút, cả nhánh trái nhỏ hơn nó, cả nhánh phải lớn
#    hơn hoặc bằng nó.
# 2. Giá trị nhỏ nhất nằm ở nút cuối cùng khi rẽ trái liên tục từ gốc, không cần duyệt cả cây.
# 3. Chèn giá trị đã có thì rẽ phải, không báo lỗi, cây chấp nhận giá trị trùng.
# 4. Tra cứu nhanh (`O(log n)`) khi cây cân đối, mỗi bước bỏ đi một nửa. Chèn liên tiếp các giá trị đã
#    sắp tăng dần thì nút nào cũng chỉ có nhánh phải, cây thành chuỗi thẳng và tra cứu tụt về `O(n)`.
#
# Bài mẫu: tìm một giá trị trong BST. Khung đệ quy: `goc is None` thì hết đường, so giá trị, rồi rẽ trái
# hoặc phải.

# %%
# 💻 Ví dụ: tìm một giá trị trong BST
def tim_bst(goc, gia_tri):
    if goc is None:                          # điều kiện dừng: đi hết cây mà không thấy
        return False
    if goc.gia_tri == gia_tri:
        return True
    if gia_tri < goc.gia_tri:
        return tim_bst(goc.trai, gia_tri)    # tìm tiếp nhánh trái
    return tim_bst(goc.phai, gia_tri)        # tìm tiếp nhánh phải


print(tim_bst(goc_vd, 3))    # True
print(tim_bst(goc_vd, 9))    # False

# %% [markdown]
# Chèn khác tìm ở hai chỗ: gặp `goc is None` thì tạo nút mới thay vì trả `False`, và sau khi rẽ xong phải
# gán kết quả lại vào `goc.trai` hoặc `goc.phai` rồi `return goc`. Vết chạy chèn `9` vào cây `goc_vd`:
#
# | Bước | Đang ở nút | So `9` với `gia_tri` | Việc |
# |---|---|---|---|
# | 1 | gốc `8` | `9 >= 8` | rẽ phải, sang nút `10` |
# | 2 | nút `10` | `9 < 10` | rẽ trái; `10.trai` đang là `None` → tạo nút mới `9`, trả về, gán vào `10.trai` |
# | 3 | trở về nút `10` | | `return goc`, nút `10` giờ có con trái `9` |
# | 4 | trở về gốc `8` | | `goc.phai = (nút 10)`, `return goc`, cây có thêm nút `9` |

# %%
# 💻 Ví dụ: chèn vào BST bằng đệ quy
def chen_vd(goc, gia_tri):
    if goc is None:
        return NutMinhHoa(gia_tri)                       # chỗ trống: tạo nút mới
    if gia_tri < goc.gia_tri:
        goc.trai = chen_vd(goc.trai, gia_tri)            # gán lại kết quả
    else:
        goc.phai = chen_vd(goc.phai, gia_tri)
    return goc                                           # luôn trả về chính nút này


goc_vd = chen_vd(goc_vd, 9)
print(goc_vd.phai.trai.gia_tri)    # 9

# %% [markdown]
# Ba hàm duyệt cây, mỗi hàm là đệ quy hai nhánh giống `de_quy_hai_nhanh` đã gặp:
#
# - `chieu_cao(goc)`: số nút trên đường dài nhất từ gốc xuống lá. Cây rỗng cao `0`.
# - `cac_la(goc)`: list giá trị các lá, từ trái sang phải.
# - `duyet_trung_thu_tu(goc)`: duyệt nhánh trái, rồi nút hiện tại, rồi nhánh phải.

# %%
# 💻 Ví dụ: chiều cao, các lá, duyệt trung thứ tự
def chieu_cao(goc):
    if goc is None:
        return 0
    return 1 + max(chieu_cao(goc.trai), chieu_cao(goc.phai))


def cac_la(goc):
    if goc is None:
        return []
    if goc.trai is None and goc.phai is None:
        return [goc.gia_tri]
    return cac_la(goc.trai) + cac_la(goc.phai)


def duyet_trung_thu_tu(goc):
    if goc is None:
        return []
    return duyet_trung_thu_tu(goc.trai) + [goc.gia_tri] + duyet_trung_thu_tu(goc.phai)


goc_mau = None
for gia_tri in [5, 2, 7, 1, 3]:
    goc_mau = chen_vd(goc_mau, gia_tri)

print(chieu_cao(goc_mau))              # 3
print(cac_la(goc_mau))                 # [1, 3, 7]
print(duyet_trung_thu_tu(goc_mau))     # [1, 2, 3, 5, 7]

# %% [markdown]
# Cây dựng từ `[5, 2, 7, 1, 3]` có gốc `5`, con trái `2` (có hai con `1` và `3`), con phải `7`. Đường dài
# nhất là `5 → 2 → 1`, ba nút, nên cao `3`. Lá là các nút không có con: `1`, `3`, `7`.
#
# Duyệt trung thứ tự cho list đã sắp tăng dần, dù thứ tự chèn lộn xộn. Đây là hệ quả của tính chất 1:
# toàn bộ nhánh trái nhỏ hơn nút, nên được liệt kê trước nút, và toàn bộ nhánh phải đứng sau.

# %%
# 💻 Ví dụ: chèn dữ liệu đã sắp tăng dần
goc_chuoi = None
for gia_tri in [1, 2, 3, 4, 5]:
    goc_chuoi = chen_vd(goc_chuoi, gia_tri)

print(chieu_cao(goc_chuoi))    # 5, cây thành chuỗi: mỗi nút chỉ có con phải

# %% [markdown]
# `1, 2, 3, 4, 5` đã sắp, mỗi số mới lớn hơn mọi số trước nên luôn rẽ phải, và 5 nút xếp thành chuỗi cao 5.
# Cây chuỗi không nhanh hơn một list. Cùng 15 giá trị `1` đến `15`, chèn từ nhỏ đến lớn thì cao 15, chèn
# theo thứ tự `8, 4, 12, 2, 6, 10, 14, 1, 3, 5, 7, 9, 11, 13, 15` (giữa trước, rồi giữa của mỗi nửa) thì chỉ
# cao 4.

# %% [markdown]
# ### 🔍 Bài tập 1.1 — Đọc cây BST
#
# **Đầu vào:** các hàm `chieu_cao`, `cac_la`, `duyet_trung_thu_tu` ở các ô ví dụ trên, và đoạn code dưới đây
# dựng cây từ list `[8, 3, 10, 1, 6, 14, 4, 7, 13]`. Bạn chỉ đọc, không cần chạy.
#
# ```python
# goc = None
# for gia_tri in [8, 3, 10, 1, 6, 14, 4, 7, 13]:
#     goc = chen_vd(goc, gia_tri)
#
# a = goc.trai.phai.gia_tri
# b = chieu_cao(goc)
# c = cac_la(goc)
# d = duyet_trung_thu_tu(goc)
# ```
#
# **Bạn viết:** điền dict `du_doan_1_1` giá trị của `a`, `b`, `c`, `d`. Gợi ý: vẽ cây ra giấy, chèn từng số
# theo vết chạy ở trên.
#
# **Đầu ra:** dict `du_doan_1_1` có bốn khoá `"a"` đến `"d"`.
#
# **Ví dụ:** với cây `[5, 2, 7, 1, 3]` ở ô ví dụ: `goc.trai.phai.gia_tri` là `3`, `chieu_cao(goc)` là `3`,
# `cac_la(goc)` là `[1, 3, 7]`.
#
# **Bộ chấm:** dựng cây như trên rồi so từng khoá. Không in đáp án.

# %%
du_doan_1_1 = {
    "a": None,    # TODO
    "b": None,    # TODO
    "c": None,    # TODO
    "d": None,    # TODO
}

# %%
kiem_tra_1_1(du_doan_1_1)

# %% [markdown]
# ### 📝 Bài tập 1.2 — Vết chạy chèn số 5
#
# **Đầu vào:** cây của bài 1.1 (dựng từ `[8, 3, 10, 1, 6, 14, 4, 7, 13]`) và lời gọi `chen_vd(goc, 5)`. Bạn
# chỉ đọc, không cần chạy.
#
# **Bạn viết:** lần theo `chen_vd(goc, 5)` như bảng vết chạy chèn `9` ở trên, rồi gán:
#
# - `cac_nut_da_so`: list `gia_tri` các nút mà `5` được so sánh, theo thứ tự từ gốc xuống.
# - `ben_nao`: nút `5` được tạo ra là con trái hay con phải của nút cuối cùng trong list trên. Trên Colab
#   chọn ở ô thả xuống bên phải dòng `ben_nao`; mở bằng công cụ khác thì sửa chuỗi thành `"trai"` hoặc
#   `"phai"`.
#
# **Đầu ra:** `cac_nut_da_so` (list số nguyên), `ben_nao` (`"trai"` hoặc `"phai"`).
#
# **Ví dụ:** chèn `9` vào cây `goc_vd` (gốc `8`, con `3` và `10`): `cac_nut_da_so` là `[8, 10]`, `ben_nao` là
# `"trai"`, vì `9 >= 8` rẽ phải sang `10`, rồi `9 < 10` nên thành con trái của `10`.
#
# **Bộ chấm:** so hai biến, không in đáp án.

# %%
cac_nut_da_so = None    # TODO
ben_nao = "chua chon"  # @param ["chua chon", "trai", "phai"]

# %%
kiem_tra_1_2(cac_nut_da_so, ben_nao)

# %% [markdown]
# ### 🐞 Bài tập 1.3 — Sửa chen_bst và tim_nho_nhat
#
# Class `NutBST` và hai hàm dưới đây cùng khuôn với `NutMinhHoa` và `chen_vd`. Hai hàm có tổng cộng hai lỗi.
#
# **Đầu vào:** tham số `goc`, `gia_tri` do bộ chấm tự truyền vào. Bạn không cần khai báo dữ liệu.
#
# **Bạn làm:** chạy ô, so các dòng `print` ở cuối với giá trị đúng ghi trong dòng chú thích, tìm hai chỗ sai
# rồi sửa ngay trong ô.
#
# - `chen_bst(goc, gia_tri)`: chèn đệ quy, nhỏ hơn rẽ trái, lớn hơn hoặc bằng rẽ phải, luôn trả về `goc`
#   (`goc` là `None` thì tạo `NutBST` mới và trả về nó).
# - `tim_nho_nhat(goc)`: giá trị nhỏ nhất trong cây.
#
# **Đầu ra:** `chen_bst` trả về nút gốc; `tim_nho_nhat` trả về số.
#
# **Ví dụ:**
#
# | Lời gọi | Kết quả đúng |
# |---|---|
# | chèn `5, 3, 8, 1, 4` rồi `duyet_trung_thu_tu(goc)` | `[1, 3, 4, 5, 8]` |
# | cùng cây đó, `tim_nho_nhat(goc)` | `1` |
# | chèn `7, 7, 7` rồi `duyet_trung_thu_tu(goc)` | `[7, 7, 7]` |
#
# **Bộ chấm:** 7 kịch bản trên các cây khác nhau, gồm cây một nút, cây toàn giá trị trùng và cây nhiều tầng.

# %%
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
        chen_bst(goc.phai, gia_tri)
    return goc


def tim_nho_nhat(goc):
    while goc.phai is not None:
        goc = goc.phai
    return goc.gia_tri


goc_thu = None
for gia_tri in [5, 3, 8, 1, 4]:
    goc_thu = chen_bst(goc_thu, gia_tri)
print(duyet_trung_thu_tu(goc_thu))    # đúng: [1, 3, 4, 5, 8]
print(tim_nho_nhat(goc_thu))          # đúng: 1

# %%
kiem_tra_1_3(chen_bst, tim_nho_nhat)

# %% [markdown]
# ### 🧪 Bài tập 1.4 — Tìm dữ liệu làm cây thành chuỗi và cây thấp
#
# **Đầu vào:** hàm `chen_vd` và `chieu_cao` ở các ô ví dụ. Bạn không cần viết hàm nào.
#
# **Bạn viết:** hai list số:
#
# - `ds_suy_bien`: đúng 5 số, sao cho chèn lần lượt vào BST rồi `chieu_cao` ra `5`.
# - `ds_can_doi`: đúng 7 số, sao cho chèn lần lượt vào BST rồi `chieu_cao` ra `3`. Gợi ý: cây 7 nút cao 3
#   thì mọi tầng đều đầy. Số nào phải chèn trước tiên?
#
# Muốn thử thì thêm một ô code, dựng cây bằng `chen_vd` như ở ô ví dụ rồi gọi `chieu_cao`.
#
# **Đầu ra:** hai biến `ds_suy_bien`, `ds_can_doi` (list số).
#
# **Ví dụ:** `[8, 3, 10, 1, 6]` chèn vào BST cho cây cao `3`, nên không đạt yêu cầu `ds_suy_bien`.
#
# **Bộ chấm:** dựng cây từ mỗi list và đo chiều cao.

# %%
ds_suy_bien = None    # TODO
ds_can_doi = None     # TODO

# %%
kiem_tra_1_4(ds_suy_bien, ds_can_doi)

# %% [markdown]
# ### 📡 Bài tập 1.5 — Chiều cao cây từ tốc độ chuyến xe
#
# Tốc độ xe tăng giảm từ từ, nên các mẫu liên tiếp gần như đã sắp. Bài này đo xem điều đó làm BST thành hình
# gì.
#
# **Đầu vào:** file `data/obd.csv` (cột `thoi_gian_s,toc_do_kmh,rpm,muc_pin_pct`, 181 dòng dữ liệu). Bạn tự mở
# file. Hai biến kết quả đã khởi tạo sẵn là `None`. Dùng `chen_bst` đã sửa ở bài 1.3 và `chieu_cao` ở ô ví dụ.
#
# **Bạn viết:** đoạn code:
#
# 1. Đọc file, bỏ dòng tiêu đề, lấy cột `toc_do_kmh` của mỗi dòng đổi sang `int`, cho vào list `toc_do` theo
#    thứ tự thời gian.
# 2. Chèn lần lượt 181 giá trị của `toc_do` vào một BST mới, gán chiều cao của nó cho `cao_theo_thoi_gian`.
# 3. Lấy các tốc độ khác nhau (`set(toc_do)`), sắp tăng dần bằng `sorted`, chèn lần lượt vào một BST mới, gán
#    chiều cao cho `cao_da_sap`.
#
# **Đầu ra:** hai biến `cao_theo_thoi_gian`, `cao_da_sap` (số nguyên).
#
# **Ví dụ:** nếu `toc_do` chỉ là `[0, 12, 25, 40]`, mỗi số lớn hơn số trước nên cây là chuỗi và
# `cao_theo_thoi_gian` là `4`.
#
# **Bộ chấm:** so hai biến với kết quả tính từ chính file.

# %%
cao_theo_thoi_gian = None    # TODO
cao_da_sap = None            # TODO

# ---------- Chỗ bạn viết ----------
# Khung cú pháp:
# toc_do = []
# with open("data/obd.csv") as f:
#     next(f)
#     for dong in f:
#         ...
# goc = None
# for gia_tri in toc_do:
#     goc = chen_bst(goc, gia_tri)
# cao_theo_thoi_gian = chieu_cao(goc)


# %%
kiem_tra_1_5(cao_theo_thoi_gian, cao_da_sap)

# %% [markdown]
# 181 mẫu mà cây cao tới 81, và 56 giá trị khác nhau đã sắp thì cây cao đúng 56, cùng chiều cao với list. Cây
# chỉ hơn list khi dữ liệu chèn vào không theo thứ tự sẵn có.

# %% [markdown]
# ---
# ## Bài 2 — Đồ thị và DFS
#
# Đồ thị là các đỉnh nối nhau bằng cạnh. Khác cây ở chỗ không có gốc, và đi theo các cạnh có thể quay về
# đỉnh đã đi qua. Mạng ECU trong xe là một đồ thị: mỗi module là một đỉnh, mỗi đường truyền giữa hai module
# là một cạnh.
#
# Cách biểu diễn phổ biến nhất là danh sách kề: một `dict`, khoá là tên đỉnh, giá trị là list các đỉnh kề.
#
# Thời lượng: khoảng 75 phút.
#
# #### 📖 Cú pháp
#
# | Cú pháp | Nghĩa | Ví dụ |
# |---|---|---|
# | `do_thi["A"]` | list các đỉnh kề của `A` | `mang_luoi_duong["Nut A"]` |
# | `do_thi.get(dinh, [])` | như trên, nhưng đỉnh không có khoá thì cho `[]` thay vì báo `KeyError` | `do_thi.get("Dich", [])` |
# | `da_tham = set()` | tập các đỉnh đã đi qua, một set dùng chung truyền xuống mọi lớp đệ quy | `dem_so_dinh_toi_duoc(do_thi, lg, da_tham)` |
# | `lang_gieng not in da_tham` | chỉ đi tiếp tới đỉnh chưa đi qua | |
# | `duong_di + [dinh]` | list mới gồm đường đi cũ nối thêm `dinh`; mỗi nhánh đệ quy có list riêng | `[1, 2] + [3]` → `[1, 2, 3]` |
# | `{"B": 5, "C": 2}` làm giá trị của đỉnh | đồ thị có trọng số: đỉnh kề kèm số (khoảng cách, thời gian) | `do_thi["A"]["B"]` → `5` |
#
# #### ⚠️ Lỗi hay gặp
#
# - Duyệt đồ thị có chu trình mà không đánh dấu đỉnh đã đi qua: từ `A` sang `B` rồi quay lại `A`, mãi mãi.
#   Python dừng sau khoảng 1000 lớp và báo `RecursionError`.
# - Viết `da_tham = set()` bên trong hàm đệ quy: mỗi lớp có một set mới trống, các lớp trên đã đi qua đỉnh
#   nào thì lớp dưới không biết. Kết quả giống như không đánh dấu.
# - `do_thi[dinh]` báo `KeyError` với đỉnh chỉ xuất hiện trong list kề của đỉnh khác, không có khoá riêng.
#   `do_thi.get(dinh, [])` an toàn hơn.
# - Đồ thị vô hướng thì mỗi cạnh ghi hai lần: `B` trong list kề của `A` thì `A` cũng phải có trong list kề
#   của `B`.
# - Dùng chung một list cho mọi nhánh rồi `.append` vào nó thì các đường đi chồng lên nhau. Dùng
#   `duong_di + [dinh]` để mỗi nhánh có list riêng.

# %%
# 💻 Ví dụ: một đồ thị nhỏ bằng danh sách kề
mang_luoi_duong = {
    "Nut A": ["Nut B", "Nut C"],
    "Nut B": ["Nut A", "Nut D"],
    "Nut C": ["Nut A", "Nut D"],
    "Nut D": ["Nut B", "Nut C", "Dich"],
}

print("Cac dinh ke voi Nut A:", mang_luoi_duong["Nut A"])
print("Nut B" in mang_luoi_duong["Nut A"] and "Nut A" in mang_luoi_duong["Nut B"])    # True

# %% [markdown]
# `Nut B` có trong list kề của `Nut A` và ngược lại: đồ thị vô hướng, đi được cả hai chiều. Chú ý `Dich` chỉ
# xuất hiện trong list kề của `Nut D`, không có khoá riêng.
#
# Đồ thị có trọng số gắn thêm một số cho mỗi cạnh. Giá trị của mỗi đỉnh là `dict` từ đỉnh kề sang trọng số:

# %%
# 💻 Ví dụ: đồ thị có trọng số
duong_co_khoang_cach = {
    "Nut A": {"Nut B": 5, "Nut C": 2},
    "Nut B": {"Nut A": 5, "Nut D": 3},
    "Nut C": {"Nut A": 2, "Nut D": 6},
    "Nut D": {"Nut B": 3, "Nut C": 6},
}

print(duong_co_khoang_cach["Nut A"]["Nut C"])    # 2: khoảng cách từ Nut A tới Nut C

# %% [markdown]
# Danh sách kề thường chỉ cho biết "nối được không". Bài toán hỏi "đi tốn bao nhiêu" thì cần trọng số.
#
# Bài này dùng đồ thị không trọng số. Để thăm hết các đỉnh đi tới được, dùng DFS (duyệt theo chiều sâu):
# từ một đỉnh, đi sâu vào đỉnh kề đầu tiên chưa thăm, đi sâu tiếp, hết đường thì lùi lại và thử đỉnh kề
# tiếp theo. Một `set` `da_tham` đánh dấu đỉnh đã đi qua.

# %%
# 💻 Ví dụ: DFS ghi lại thứ tự thăm
def duyet_dfs(do_thi, dinh, da_tham, thu_tu):
    da_tham.add(dinh)
    thu_tu.append(dinh)
    for lang_gieng in do_thi.get(dinh, []):
        if lang_gieng not in da_tham:
            duyet_dfs(do_thi, lang_gieng, da_tham, thu_tu)
    return thu_tu


print(duyet_dfs(mang_luoi_duong, "Nut A", set(), []))
# ['Nut A', 'Nut B', 'Nut D', 'Nut C', 'Dich']

# %% [markdown]
# Vết chạy `duyet_dfs(mang_luoi_duong, "Nut A", set(), [])`:
#
# | Bước | Thăm | `da_tham` sau khi thêm | Đỉnh kề, thứ tự thử |
# |---|---|---|---|
# | 1 | `Nut A` | `{A}` | `Nut B`, `Nut C`. Đi `Nut B` trước |
# | 2 | `Nut B` | `{A, B}` | `Nut A` đã thăm, bỏ. `Nut D` chưa, đi |
# | 3 | `Nut D` | `{A, B, D}` | `Nut B` đã thăm; `Nut C` chưa, đi |
# | 4 | `Nut C` | `{A, B, D, C}` | `Nut A`, `Nut D` đều đã thăm. Hết đường, lùi về `Nut D` |
# | 5 | `Dich` | `{A, B, D, C, Dich}` | `Nut D` thử tiếp đỉnh kề cuối là `Dich`, chưa thăm, đi. `Dich` không có khoá nên `.get` cho `[]`, hết đường |
#
# Sau bước 5 mọi lớp đệ quy lùi dần về `Nut A`, các đỉnh kề còn lại đều đã thăm, hàm kết thúc. Thứ tự thăm
# là `Nut A, Nut B, Nut D, Nut C, Dich`.
#
# Bài mẫu: đếm số đỉnh đi tới được từ một đỉnh. Cùng khung DFS, nhưng trả về một số và dùng một `set` chung.

# %%
# 💻 Ví dụ: đếm số đỉnh đi tới được
def dem_so_dinh_toi_duoc(do_thi, dinh_bat_dau, da_tham=None):
    if da_tham is None:
        da_tham = set()
    da_tham.add(dinh_bat_dau)
    for lang_gieng in do_thi.get(dinh_bat_dau, []):
        if lang_gieng not in da_tham:
            dem_so_dinh_toi_duoc(do_thi, lang_gieng, da_tham)
    return len(da_tham)


print(dem_so_dinh_toi_duoc(mang_luoi_duong, "Nut A"))    # 5: Nut A, B, C, D và Dich

# %%
# 💻 Ví dụ: duyệt không đánh dấu đỉnh đã đi qua
def di_khong_danh_dau(do_thi, dinh):
    for lang_gieng in do_thi.get(dinh, []):
        di_khong_danh_dau(do_thi, lang_gieng)


try:
    di_khong_danh_dau(mang_luoi_duong, "Nut A")
except RecursionError as loi:
    print("RecursionError:", loi)

# %% [markdown]
# `Nut A` sang `Nut B` rồi quay lại `Nut A`, cứ thế cho tới khi Python dừng. Đồ thị là cây (không có chu
# trình) thì không cần `da_tham`. Hầu hết mạng thực tế có chu trình, nên cần.
#
# Mạng ECU dưới đây dùng cho các bài tập. Đây là mô hình đơn giản hoá dùng cho bài tập, không phải sơ đồ của
# một chiếc xe cụ thể: `CAN` là đường truyền chung, `ECU` là bộ điều khiển trung tâm.

# %%
# 💻 Ví dụ: mạng ECU dùng cho các bài tập
mang_ecu = {
    "ECU": ["CAN", "Pin"],
    "CAN": ["ECU", "ABS", "LiDAR", "GPS"],
    "ABS": ["CAN", "BanhTruoc"],
    "BanhTruoc": ["ABS"],
    "LiDAR": ["CAN"],
    "GPS": ["CAN"],
    "Pin": ["ECU"],
}

print(mang_ecu["ECU"])    # ['CAN', 'Pin']

# %% [markdown]
# ### 🔍 Bài tập 2.1 — Đọc đồ thị mạng ECU
#
# **Đầu vào:** `mang_ecu` ở ô ví dụ trên, hàm `dem_so_dinh_toi_duoc` ở ô ví dụ trước đó, và `mang_khong_can`
# dưới đây (mạng đã bỏ module `CAN`). Bạn chỉ đọc, không cần chạy.
#
# ```python
# mang_khong_can = {
#     "ECU": ["Pin"],
#     "ABS": ["BanhTruoc"],
#     "BanhTruoc": ["ABS"],
#     "LiDAR": [],
#     "GPS": [],
#     "Pin": ["ECU"],
# }
#
# a = len(mang_ecu["CAN"])
# b = "CAN" in mang_ecu["ABS"]
# c = dem_so_dinh_toi_duoc(mang_ecu, "ECU")
# d = dem_so_dinh_toi_duoc(mang_khong_can, "ECU")
# ```
#
# **Bạn viết:** điền dict `du_doan_2_1` giá trị của `a`, `b`, `c`, `d`.
#
# **Đầu ra:** dict `du_doan_2_1` có bốn khoá `"a"` đến `"d"`. `"b"` là `True` hoặc `False`.
#
# **Ví dụ:** với `mang_luoi_duong`: `len(mang_luoi_duong["Nut D"])` là `3`, và
# `dem_so_dinh_toi_duoc(mang_luoi_duong, "Nut A")` là `5`.
#
# **Bộ chấm:** chạy đoạn code trên và so từng khoá.

# %%
du_doan_2_1 = {
    "a": None,    # TODO
    "b": None,    # TODO
    "c": None,    # TODO
    "d": None,    # TODO
}

# %%
kiem_tra_2_1(du_doan_2_1)

# %% [markdown]
# ### 📝 Bài tập 2.2 — Vết chạy DFS trên mạng ECU
#
# **Đầu vào:** `mang_ecu`, hàm `duyet_dfs` ở ô ví dụ, và lời gọi `duyet_dfs(mang_ecu, "ECU", set(), [])`. Bạn
# chỉ đọc, không cần chạy.
#
# **Bạn viết:** lần theo như bảng vết chạy của `mang_luoi_duong` ở trên, gán `thu_tu_tham`: list các đỉnh
# theo thứ tự được thăm, bắt đầu từ `"ECU"`.
#
# **Đầu ra:** `thu_tu_tham` (list 7 chuỗi).
#
# **Ví dụ:** với `mang_luoi_duong` từ `"Nut A"` thì thứ tự là `["Nut A", "Nut B", "Nut D", "Nut C", "Dich"]`.
#
# **Bộ chấm:** so list, không in đáp án.

# %%
thu_tu_tham = None    # TODO

# %%
kiem_tra_2_2(thu_tu_tham)

# %% [markdown]
# ### 🐞 Bài tập 2.3 — Sửa hàm đếm đỉnh đi tới được
#
# Hàm dưới đây cùng khuôn với bản ở ô ví dụ nhưng có hai lỗi. Một lỗi làm hàm báo `RecursionError` trên mạng
# có chu trình, một lỗi làm hàm báo `KeyError` với một số đồ thị.
#
# **Đầu vào:** tham số `do_thi`, `dinh_bat_dau` do bộ chấm tự truyền vào. Bạn không cần khai báo dữ liệu.
#
# **Bạn làm:** chạy ô, đọc tên lỗi các dòng `thu(...)` in ra, tìm và sửa lỗi thứ nhất. Chạy lại để thấy lỗi
# thứ hai. Sửa ngay trong ô.
#
# **Đầu ra:** số `int`: số đỉnh đi tới được từ `dinh_bat_dau`, tính cả chính nó.
#
# **Ví dụ:**
#
# | Lời gọi | Kết quả đúng |
# |---|---|
# | `dem_so_dinh_toi_duoc(mang_ecu, "ECU")` | `7` |
# | `dem_so_dinh_toi_duoc(mang_luoi_duong, "Nut A")` | `5` |
# | `dem_so_dinh_toi_duoc({"A": []}, "A")` | `1` |
#
# **Bộ chấm:** gọi hàm 6 lần, gồm cả đỉnh bắt đầu không có trong đồ thị, và gọi hai lần liên tiếp trên hai
# đồ thị khác nhau.

# %%
def dem_so_dinh_toi_duoc(do_thi, dinh_bat_dau, da_tham=None):
    da_tham = set()
    da_tham.add(dinh_bat_dau)
    for lang_gieng in do_thi[dinh_bat_dau]:
        if lang_gieng not in da_tham:
            dem_so_dinh_toi_duoc(do_thi, lang_gieng, da_tham)
    return len(da_tham)


thu(dem_so_dinh_toi_duoc, mang_ecu, "ECU")
thu(dem_so_dinh_toi_duoc, mang_luoi_duong, "Nut A")
thu(dem_so_dinh_toi_duoc, {"A": []}, "A")

# %%
kiem_tra_2_3(dem_so_dinh_toi_duoc)

# %% [markdown]
# Bài mẫu cho bài 2.4: đếm số đường đi từ một đỉnh tới đỉnh đích, không đi qua đỉnh nào hai lần trên cùng
# một đường. Điểm khác với `dem_so_dinh_toi_duoc`: mỗi nhánh có đường đi riêng
# `duong_di + [dinh]`, không dùng chung một `set`, vì hai đường khác nhau được phép đi qua cùng một đỉnh.

# %%
# 💻 Ví dụ: đếm số đường đi
def dem_so_duong_di(do_thi, diem_dau, diem_cuoi, duong_di=None):
    if duong_di is None:
        duong_di = []
    duong_di = duong_di + [diem_dau]                  # list mới cho nhánh này
    if diem_dau == diem_cuoi:
        return 1
    tong = 0
    for lang_gieng in do_thi.get(diem_dau, []):
        if lang_gieng not in duong_di:                # không đi lại đỉnh đã có trên đường này
            tong += dem_so_duong_di(do_thi, lang_gieng, diem_cuoi, duong_di)
    return tong


print(dem_so_duong_di(mang_luoi_duong, "Nut A", "Dich"))    # 2

# %% [markdown]
# Hai đường: `Nut A → Nut B → Nut D → Dich` và `Nut A → Nut C → Nut D → Dich`. Cả hai đi qua `Nut D`. Nếu
# dùng một `set` chung, đường thứ hai bị chặn ngay ở `Nut D` vì đường thứ nhất đã đánh dấu nó.
#
# ### 🎯 Bài tập 2.4 — Tìm tất cả đường đi bằng DFS
#
# **Đầu vào:** tham số `do_thi`, `diem_dau`, `diem_cuoi` do bộ chấm tự truyền vào. Bạn không cần khai báo dữ
# liệu.
#
# **Bạn viết:** hàm đệ quy `tim_tat_ca_duong_di(do_thi, diem_dau, diem_cuoi, duong_di=None)` cùng khung với
# `dem_so_duong_di`, nhưng gom các đường đi thành list thay vì đếm. Các láng giềng được thử theo thứ tự xuất
# hiện trong list kề.
#
# **Đầu ra:** list các đường đi, mỗi đường đi là một list các đỉnh theo thứ tự đi qua. Không có đường nào thì
# trả `[]`.
#
# **Ví dụ:**
#
# | Lời gọi | Kết quả |
# |---|---|
# | `tim_tat_ca_duong_di(mang_luoi_duong, "Nut A", "Dich")` | `[["Nut A", "Nut B", "Nut D", "Dich"], ["Nut A", "Nut C", "Nut D", "Dich"]]` |
# | `tim_tat_ca_duong_di({"A": ["B"], "B": ["A"]}, "A", "A")` | `[["A"]]` |
# | `tim_tat_ca_duong_di({"A": ["B"], "B": []}, "A", "C")` | `[]` |
#
# **Bộ chấm:** gọi hàm 5 lần, gồm hai lần trên mạng ECU và `mang_luoi_duong`.

# %%
def tim_tat_ca_duong_di(do_thi, diem_dau, diem_cuoi, duong_di=None):
    # TODO: cùng khung dem_so_duong_di; gặp đích thì trả [duong_di], còn lại ghép kết quả các nhánh
    pass  # Bỏ pass khi hoàn thiện hàm


# %%
kiem_tra_2_4(tim_tat_ca_duong_di)

# %% [markdown]
# #### 📖 Đọc được
#
# Một cách duyệt khác hay gặp trong code là BFS (duyệt theo chiều rộng): thăm hết các đỉnh kề của một đỉnh
# rồi mới đi sâu hơn, nhờ một hàng đợi `deque` (đã gặp). Bạn chưa phải viết, chỉ cần đọc hiểu
# khi gặp.
#
# | Cú pháp | Nghĩa | Ví dụ |
# |---|---|---|
# | `hang_doi = deque([dinh])` | hàng đợi các đỉnh chờ xét, ban đầu chỉ có đỉnh bắt đầu | |
# | `dinh = hang_doi.popleft()` | lấy đỉnh vào hàng sớm nhất ra xét | |
# | `hang_doi.append(lang_gieng)` | thêm đỉnh kề chưa thăm vào cuối hàng | |

# %%
# 💻 Ví dụ: BFS trên mạng ECU
from collections import deque


def duyet_bfs(do_thi, dinh_bat_dau):
    da_tham = [dinh_bat_dau]
    hang_doi = deque([dinh_bat_dau])
    while hang_doi:
        dinh = hang_doi.popleft()
        for lang_gieng in do_thi[dinh]:
            if lang_gieng not in da_tham:
                da_tham.append(lang_gieng)
                hang_doi.append(lang_gieng)
    return da_tham


print(duyet_bfs(mang_ecu, "ECU"))
# ['ECU', 'CAN', 'Pin', 'ABS', 'LiDAR', 'GPS', 'BanhTruoc']

# %% [markdown]
# BFS thăm `CAN` và `Pin` (hai đỉnh kề của `ECU`) trước, rồi mới tới các đỉnh cách `ECU` hai bước. DFS ở bài
# 2.2 thì từ `CAN` đi sâu xuống `ABS`, `BanhTruoc` trước khi quay lại. Cả hai đều thăm đủ 7 đỉnh, chỉ khác
# thứ tự.

# %% [markdown]
# ---
# ## Bài 3 — Quy hoạch động và memoization
#
# Có những bài toán mà lời giải gọi lại chính nó với đầu vào nhỏ hơn, và cùng một đầu vào nhỏ bị gọi đi gọi
# lại nhiều lần. Quy hoạch động tránh việc đó: tính một lần, nhớ kết quả (memoization), lần sau lấy ra dùng.
#
# Thời lượng: khoảng 60 phút.
#
# #### 📖 Cú pháp
#
# | Cú pháp | Nghĩa | Ví dụ |
# |---|---|---|
# | `cache = {}` | dict ghi kết quả đã tính, khoá là đầu vào, giá trị là kết quả | `cache[5] = 8` |
# | `if n in cache: return cache[n]` | đã tính rồi thì lấy ra, không gọi đệ quy nữa | |
# | `cache[n] = ket_qua` | ghi kết quả vào trước khi `return` | |
# | `ham(n - 1, cache)` | truyền cùng một `cache` xuống mọi lời gọi đệ quy | |
#
# #### ⚠️ Lỗi hay gặp
#
# - Tạo `cache = {}` bên trong hàm mà không nhận từ tham số: mỗi lời gọi có cache trống riêng, không nhớ
#   được gì. Kết quả đúng nhưng chậm y hệt bản không tối ưu.
# - Quên ghi `cache[n] = ket_qua` trước khi `return`: cache luôn trống.
# - Sai điều kiện dừng ở các giá trị nhỏ nhất, như `n <= 1` trả `n` trong khi bài toán cần `1`: sai toàn bộ
#   các giá trị sau.
# - Dùng memoization cho hàm có kết quả phụ thuộc vào thứ khác ngoài tham số (giờ hệ thống, một biến bên
#   ngoài thay đổi): cache nhớ kết quả cũ, lần gọi sau sai.

# %%
# 💻 Ví dụ: Fibonacci không nhớ kết quả
import time


def fib_khong_memo(n):
    if n <= 1:
        return n
    return fib_khong_memo(n - 1) + fib_khong_memo(n - 2)


bat_dau = time.perf_counter()
print(fib_khong_memo(28))
print("khong nho ket qua:", round(time.perf_counter() - bat_dau, 3), "giay")

# %% [markdown]
# Vết chạy `fib(5)` không nhớ: mỗi lời gọi tính lại từ đầu, dù giá trị đó đã tính rồi.
#
# | Lời gọi `fib(2)` | Xuất phát từ | Đã tính trước chưa? |
# |---|---|---|
# | lần 1 | `fib(5)` → `fib(4)` → `fib(3)` → `fib(2)` | chưa, tính từ đầu |
# | lần 2 | `fib(5)` → `fib(4)` → `fib(2)` | có (lần 1), nhưng không nhớ, tính lại |
# | lần 3 | `fib(5)` → `fib(3)` → `fib(2)` | có, vẫn tính lại lần thứ ba |
#
# `fib(2)` bị tính ba lần, đều ra `1`. Đó là các bài toán con lặp lại. Dưới đây là hai bản cùng đếm số lời
# gọi, ghi mỗi `n` được gọi vào list `dem`: bản không cache và bản có cache.

# %%
# 💻 Ví dụ: đếm số lời gọi với và không có cache
def fib_dem(n, dem):
    dem.append(n)
    if n <= 1:
        return n
    return fib_dem(n - 1, dem) + fib_dem(n - 2, dem)


def fib_cache_dem(n, cache, dem):
    dem.append(n)
    if n in cache:
        return cache[n]
    if n <= 1:
        ket_qua = n
    else:
        ket_qua = fib_cache_dem(n - 1, cache, dem) + fib_cache_dem(n - 2, cache, dem)
    cache[n] = ket_qua
    return ket_qua


dem_khong_cache = []
dem_co_cache = []
fib_dem(20, dem_khong_cache)
fib_cache_dem(20, {}, dem_co_cache)
print(len(dem_khong_cache), len(dem_co_cache))    # 21891 39

# %% [markdown]
# `fib(20)` mất 21 891 lời gọi khi không cache, 39 khi có cache. Bài mẫu memoization trên một bài toán khác:
# đếm số cách leo hết `n` bậc thang, mỗi lần bước 1 hoặc 2 bậc. `cach(n) = cach(n-1) + cach(n-2)`, và
# `cach(0) = cach(1) = 1`.

# %%
# 💻 Ví dụ: số cách leo thang, có cache
def so_cach_leo_thang(n, cache=None):
    if cache is None:
        cache = {}
    if n in cache:                  # đã tính rồi: lấy ra, không tính lại
        return cache[n]
    if n <= 1:                      # điều kiện dừng
        return 1
    ket_qua = so_cach_leo_thang(n - 1, cache) + so_cach_leo_thang(n - 2, cache)
    cache[n] = ket_qua              # ghi vào trước khi trả về
    return ket_qua


print(so_cach_leo_thang(5))     # 8
print(so_cach_leo_thang(30))    # 1346269, chạy gần như tức thì

# %% [markdown]
# Tính chất của memoization:
#
# 1. `cache` là một dict dùng chung xuyên suốt mọi lớp đệ quy, truyền qua tham số ở mỗi lời gọi. Mỗi lớp
#    tạo `cache` riêng thì không lớp nào thấy gì của lớp khác.
# 2. Khoá của `cache` là đầu vào (`n`). Kiểm tra `n in cache` trước khi tính.
# 3. Điều kiện dừng không ghi vào `cache` (n nhỏ nhất trả thẳng giá trị đã biết).
# 4. Chỉ dùng được khi hàm cho cùng đầu vào thì ra cùng kết quả.

# %% [markdown]
# #### 📖 Đọc được
#
# Python có sẵn memoization: đặt `@lru_cache(maxsize=None)` ngay trên dòng `def`, hàm tự nhớ kết quả theo
# tham số. Bạn chưa phải viết, chỉ cần đọc hiểu khi gặp.
#
# | Cú pháp | Nghĩa | Ví dụ |
# |---|---|---|
# | `from functools import lru_cache` | nạp công cụ nhớ kết quả có sẵn | |
# | `@lru_cache(maxsize=None)` | đặt trên dòng `def`: Python tự giữ cache, không giới hạn số mục | |
# | `ham.cache_info()` | thống kê: bao nhiêu lần trúng cache (`hits`), bao nhiêu lần phải tính (`misses`) | |

# %%
# 💻 Ví dụ: @lru_cache
from functools import lru_cache


@lru_cache(maxsize=None)
def so_cach_leo_thang_lru(n):
    if n <= 1:
        return 1
    return so_cach_leo_thang_lru(n - 1) + so_cach_leo_thang_lru(n - 2)


print(so_cach_leo_thang_lru(30))
print(so_cach_leo_thang_lru.cache_info())    # hits=28, misses=31

# %% [markdown]
# 31 giá trị `n` từ 0 đến 30 mỗi giá trị tính một lần (`misses=31`), còn 28 lần gặp lại giá trị đã có
# (`hits=28`). Đây chính là việc `so_cach_leo_thang` ở trên làm bằng tay.
#
# ### 🔍 Bài tập 3.1 — Đọc số lời gọi của fib
#
# **Đầu vào:** hai hàm `fib_dem` và `fib_cache_dem` ở ô ví dụ phía trên. Bạn chỉ đọc, không cần chạy.
#
# **Bạn viết:** điền dict `du_doan_3_1`:
#
# - `"a"`: khi chạy `fib_dem(5, dem)`, giá trị `2` xuất hiện trong list `dem` bao nhiêu lần (tức `fib(2)`
#   bị gọi bao nhiêu lần)?
# - `"b"`: khi chạy `fib_dem(6, dem)`, `len(dem)` bằng bao nhiêu?
# - `"c"`: khi chạy `fib_cache_dem(6, {}, dem)`, `len(dem)` bằng bao nhiêu? Tính cả các lời gọi gặp cache.
#
# Gợi ý: gọi `lg(n)` là số lời gọi khi chạy `fib_dem(n, dem)`. Khi đó `lg(0) = lg(1) = 1` và
# `lg(n) = 1 + lg(n-1) + lg(n-2)`.
#
# **Đầu ra:** dict `du_doan_3_1` có ba khoá `"a"`, `"b"`, `"c"`.
#
# **Ví dụ:** với `n = 3`: `fib_dem(3, dem)` gọi `fib(3)`, `fib(2)`, `fib(1)`, `fib(0)`, `fib(1)`, nên `len(dem)`
# là `5` và `1` xuất hiện `2` lần.
#
# **Bộ chấm:** chạy hai hàm và so từng khoá, không in đáp án.

# %%
du_doan_3_1 = {
    "a": None,    # TODO
    "b": None,    # TODO
    "c": None,    # TODO
}

# %%
kiem_tra_3_1(du_doan_3_1)

# %% [markdown]
# ### 📝 Bài tập 3.2 — Vết chạy cache của so_cach_leo_thang(4)
#
# **Đầu vào:** hàm `so_cach_leo_thang` ở ô ví dụ, và lời gọi `so_cach_leo_thang(4)`. Bạn chỉ đọc, không cần
# chạy.
#
# **Bạn viết:** lần theo lời gọi, gán:
#
# - `thu_tu_ghi_cache`: list các khoá `n` theo thứ tự được ghi vào `cache` (mỗi lần chạy dòng
#   `cache[n] = ket_qua`).
# - `cache_4`: giá trị `cache[4]` khi hàm chạy xong.
#
# **Đầu ra:** `thu_tu_ghi_cache` (list số nguyên), `cache_4` (số nguyên).
#
# **Ví dụ:** với `so_cach_leo_thang(3)`: `thu_tu_ghi_cache` là `[2, 3]` và `cache_3` là `3`. Lời gọi `n = 1` và
# `n = 0` chạm điều kiện dừng nên không ghi cache.
#
# **Bộ chấm:** chạy hàm với một dict ghi lại thứ tự khoá, so hai biến, không in đáp án.

# %%
thu_tu_ghi_cache = None    # TODO
cache_4 = None             # TODO

# %%
kiem_tra_3_2(thu_tu_ghi_cache, cache_4)

# %% [markdown]
# ### 🐞 Bài tập 3.3 — Sửa hàm đếm cách leo thang có cache
#
# Hàm dưới đây cùng khuôn với `so_cach_leo_thang` ở ô ví dụ, có hai lỗi: một lỗi làm kết quả sai, một lỗi
# làm hàm chậm.
#
# **Đầu vào:** tham số `n` do bộ chấm tự truyền vào. Bạn không cần khai báo dữ liệu.
#
# **Bạn làm:** chạy ô, so kết quả các dòng `thu(...)` với bảng ví dụ để thấy lỗi làm sai kết quả, và sửa. Rồi
# chạy ô kiểm tra: kịch bản `so_cach_leo_thang(25)` báo số lời gọi quá nhiều, so `cache` trong hàm với bản ở ô
# ví dụ để tìm lỗi thứ hai và sửa.
#
# **Đầu ra:** số `int`: số cách leo hết `n` bậc.
#
# **Ví dụ:**
#
# | Lời gọi | Kết quả đúng |
# |---|---|
# | `so_cach_leo_thang(0)` | `1` |
# | `so_cach_leo_thang(5)` | `8` |
# | `so_cach_leo_thang(10)` | `89` |
#
# **Bộ chấm:** gọi hàm với `0`, `1`, `5`, `10`, rồi `25` và đếm số lần hàm được gọi: bản đúng gọi dưới 100
# lần, bản chưa sửa gọi hàng trăm nghìn lần.

# %%
def so_cach_leo_thang(n, cache=None):
    cache = {}
    if n in cache:
        return cache[n]
    if n <= 1:
        return n
    ket_qua = so_cach_leo_thang(n - 1, cache) + so_cach_leo_thang(n - 2, cache)
    cache[n] = ket_qua
    return ket_qua


thu(so_cach_leo_thang, 0)
thu(so_cach_leo_thang, 5)
thu(so_cach_leo_thang, 10)

# %%
kiem_tra_3_3(so_cach_leo_thang)

# %% [markdown]
# ---
# ## Dự án tuần 6 — Mạng ECU của xe
#
# `ma_loi.csv` ghi các mã lỗi ECU đã báo trong chuyến xe. Ba mã trong đó liên quan tới module của `mang_ecu`:
# `U0121` (mất liên lạc với ABS), `C0035` (cảm biến bánh trước lỗi), `P0562` (điện áp hệ thống thấp). Dự án hỏi:
# khi một module hỏng, bao nhiêu module khác mất liên lạc với `ECU`?
#
# Phần 1 sửa một hàm trả lời câu hỏi đó. Phần 2 chạy hàm trên các dòng mã lỗi thật của chuyến xe.
#
# Thời lượng: khoảng 45 phút.
#
# #### 🐞 Phần 1 — Sửa hàm module_mat_lien_lac
#
# `module_mat_lien_lac(mang, module_hong)`: bỏ `module_hong` ra khỏi mạng rồi trả về tập (set) các module
# không còn đi tới được từ `ECU`. Bản dưới đây có một lỗi: lần gọi đầu cho kết quả đúng, nhưng lần gọi thứ
# hai trên cùng một mạng thì sai.
#
# **Đầu vào:** tham số `mang`, `module_hong` do bộ chấm tự truyền vào; hàm `tap_toi_duoc` cho sẵn (đúng, không
# sửa). Bạn không cần khai báo dữ liệu.
#
# **Bạn làm:** chạy ô. Ba dòng `thu(...)` cuối gọi hàm hai lần liên tiếp trên cùng một mạng `mang_thu` rồi
# in số module còn lại trong mạng. So với giá trị đúng ghi trong chú thích, tìm chỗ sai và sửa ngay trong ô.
#
# **Đầu ra:** `set` các tên module. Module hỏng không tính vào kết quả.
#
# **Ví dụ:**
#
# | Lời gọi | Kết quả đúng |
# |---|---|
# | `module_mat_lien_lac(mang_ecu, "ABS")` | `{"BanhTruoc"}` |
# | `module_mat_lien_lac(mang_ecu, "CAN")` | `{"ABS", "BanhTruoc", "LiDAR", "GPS"}` |
# | `module_mat_lien_lac(mang_ecu, "Pin")` | `set()` |
#
# **Bộ chấm:** 7 kịch bản, gồm gọi hai lần trên cùng một mạng, và kiểm tra mạng truyền vào không bị đổi.

# %%
def tap_toi_duoc(do_thi, dinh, da_tham=None):
    if da_tham is None:
        da_tham = set()
    da_tham.add(dinh)
    for lang_gieng in do_thi.get(dinh, []):
        if lang_gieng not in da_tham:
            tap_toi_duoc(do_thi, lang_gieng, da_tham)
    return da_tham


def module_mat_lien_lac(mang, module_hong):
    mang_con_lai = mang
    del mang_con_lai[module_hong]
    toi_duoc = tap_toi_duoc(mang_con_lai, "ECU")
    return set(mang_con_lai) - toi_duoc


mang_thu = dict(mang_ecu)
thu(module_mat_lien_lac, mang_thu, "ABS")    # đúng: {'BanhTruoc'}
thu(module_mat_lien_lac, mang_thu, "CAN")    # đúng: {'ABS', 'BanhTruoc', 'LiDAR', 'GPS'}
print(len(mang_thu), "module còn trong mang_thu; đúng ra phải còn 7")

# %%
kiem_tra_du_an(module_mat_lien_lac)

# %% [markdown]
# #### 📡 Phần 2 — Mã lỗi và module mất liên lạc
#
# **Đầu vào:** file `data/ma_loi.csv` (cột `thoi_gian_s,ma_loi`, 15 dòng), bạn tự mở; `mang_ecu`; hàm
# `module_mat_lien_lac` đã sửa ở phần 1; bảng `module_theo_ma` cho sẵn. Hai biến kết quả đã khởi tạo sẵn là
# `None`.
#
# **Bạn viết:** đoạn code đọc từng dòng của file (bỏ tiêu đề). Dòng nào có mã nằm trong `module_theo_ma` thì:
#
# - tăng `so_dong_da_tinh` thêm 1;
# - cộng vào `tong_mat_lien_lac` số phần tử của `module_mat_lien_lac(mang_ecu, module)`, với `module` là module
#   ứng với mã đó trong `module_theo_ma`.
#
# Mã không có trong bảng (như `P0113`) thì bỏ qua.
#
# **Đầu ra:** hai biến `so_dong_da_tinh`, `tong_mat_lien_lac` (số nguyên).
#
# **Ví dụ:** ba dòng `47.10,P0113`, `113.20,C0035`, `113.40,U0121`: `P0113` bỏ qua; `C0035` ứng với
# `BanhTruoc`, hỏng module này thì không module nào khác mất liên lạc, cộng `0`; `U0121` ứng với `ABS`, cộng
# `1` (module `BanhTruoc`). Kết quả: `so_dong_da_tinh` là `2`, `tong_mat_lien_lac` là `1`.
#
# **Bộ chấm:** so hai biến với kết quả tính từ chính file.

# %%
module_theo_ma = {"U0121": "ABS", "C0035": "BanhTruoc", "P0562": "Pin"}

so_dong_da_tinh = None       # TODO
tong_mat_lien_lac = None     # TODO

# ---------- Chỗ bạn viết ----------
# Khung cú pháp:
# so_dong_da_tinh = 0
# tong_mat_lien_lac = 0
# with open("data/ma_loi.csv") as f:
#     next(f)
#     for dong in f:
#         ma = ...


# %%
kiem_tra_du_an_2(tong_mat_lien_lac, so_dong_da_tinh)

# %% [markdown]
# Vẽ mạng ECU khi module `CAN` hỏng, các module mất liên lạc tô đỏ.

# %%
from tests.tien_ich_du_lieu import ve_mang_ecu

ve_mang_ecu(mang_ecu, module_mat_lien_lac(dict(mang_ecu), "CAN"))

# %% [markdown]
# ---
# ## Tổng kết tuần 6
#
# Chạy ô dưới để kiểm tra toàn bộ bài trong tuần.

# %%
ket_qua = [
    kiem_tra_1_1(du_doan_1_1),
    kiem_tra_1_2(cac_nut_da_so, ben_nao),
    kiem_tra_1_3(chen_bst, tim_nho_nhat),
    kiem_tra_1_4(ds_suy_bien, ds_can_doi),
    kiem_tra_1_5(cao_theo_thoi_gian, cao_da_sap),
    kiem_tra_2_1(du_doan_2_1),
    kiem_tra_2_2(thu_tu_tham),
    kiem_tra_2_3(dem_so_dinh_toi_duoc),
    kiem_tra_2_4(tim_tat_ca_duong_di),
    kiem_tra_3_1(du_doan_3_1),
    kiem_tra_3_2(thu_tu_ghi_cache, cache_4),
    kiem_tra_3_3(so_cach_leo_thang),
    kiem_tra_du_an(module_mat_lien_lac),
    kiem_tra_du_an_2(tong_mat_lien_lac, so_dong_da_tinh),
]

print(f"\nTONG KET TUAN 6: {sum(ket_qua)}/{len(ket_qua)} bai dat.")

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
#    trong Drive), chọn repo của bạn, đường dẫn `week6/week_6.ipynb`, ghi commit
#    message dạng `week6: hoan thanh bai tap`.
# 3. Mở tab Actions của repo: dấu xanh là mọi bài đạt, dấu đỏ là còn bài sai.
