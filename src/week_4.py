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
# [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/dongthethang2k15kkk/15-weeks-of-military-training/blob/main/week4/week_4.ipynb)
#
# # Tuần 4 — Kế thừa, đa hình & Cấu trúc dữ liệu tuyến tính
#
# **Mục tiêu sau tuần này, bạn phải làm được:**
#
# 1. Viết lớp con kế thừa lớp cha, dùng `super()`, ghi đè phương thức, tự định nghĩa loại lỗi riêng.
# 2. Dùng đa hình để một đoạn code làm việc với nhiều loại object, và biết khi nào kế thừa, khi nào kết hợp.
# 3. Dùng Stack và Queue (`list`, `deque`) để xử lý lệnh, waypoint và lọc nhiễu dữ liệu cảm biến.
# 4. Tự viết danh sách liên kết (linked list) bằng các node nối nhau.
# 5. Viết máy tính diện tích đa giác bằng kế thừa.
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
FILE_TESTS = ("runner.py", "test_week4.py", "tien_ich_du_lieu.py")
FILE_DATA = ("khoang_cach_truoc.csv", "obd.csv", "gps.nmea")

# Mở notebook từ thư mục week4/ trên máy: lùi ra thư mục gốc, nơi có sẵn tests/.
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

from tests.test_week4 import (
    kiem_tra_1_1,
    kiem_tra_1_2,
    kiem_tra_2_1,
    kiem_tra_2_2,
    kiem_tra_2_3,
    kiem_tra_3_1,
    kiem_tra_3_2,
    kiem_tra_3_3,
    kiem_tra_3_4,
    kiem_tra_4_1,
    kiem_tra_4_2,
    kiem_tra_du_an,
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
# 1. Sửa xong ô code phải chạy lại chính ô đó rồi mới chạy ô kiểm tra.
# 2. Chưa làm gì mà chạy ô kiểm tra thì nó báo FAIL. Đó là trạng thái bình thường lúc mới mở
#    notebook.
# 3. Dòng "mong đợi" trong báo lỗi cho biết đáp án đúng phải trông ra sao. So nó với dòng
#    "thực tế" để biết lệch ở đâu.
#
# Chạy lại cả notebook từ đầu bằng `Runtime > Restart and run all` nếu thấy kết quả lộn xộn
# không giải thích được.

# %% [markdown]
# ---
# ## Bài 1 — Kế thừa
#
# Đèn pha, đèn phanh, đèn xi nhan đều là đèn: cùng có vị trí, công suất, cùng tính được dòng
# điện. Kế thừa cho viết phần chung một lần ở lớp cha, mỗi lớp con chỉ viết phần riêng của nó.
# Quan hệ ở đây là "là một": đèn pha **là một** đèn.
#
# #### 📖 Cú pháp
#
# | Cú pháp | Nghĩa | Ví dụ |
# |---|---|---|
# | `class Con(Cha):` | lớp `Con` kế thừa lớp `Cha`: object của `Con` có sẵn mọi thuộc tính và phương thức của `Cha` | `class DenPha(Den):` |
# | `super().__init__(...)` | trong `__init__` của lớp con: gọi `__init__` của lớp cha để gán phần thuộc tính chung | `super().__init__(vi_tri, cong_suat_w)` |
# | ghi đè (override) | lớp con viết lại phương thức trùng tên với lớp cha. Gọi qua object lớp con thì bản của lớp con chạy | `def mo_ta(self):` trong `DenXiNhan` |
# | `super().ten_phuong_thuc(...)` | gọi bản của lớp cha từ trong phương thức lớp con, để nối thêm thay vì viết lại | `return super().mo_ta() + ", che do xa"` |
# | `isinstance(obj, Lop)` | `True` nếu `obj` là object của `Lop`, hoặc của một lớp con của `Lop` | `isinstance(den_pha, Den)` → `True` |
# | `issubclass(Con, Cha)` | `True` nếu `Con` kế thừa `Cha`, trực tiếp hoặc qua nhiều đời | `issubclass(ValueError, Exception)` → `True` |
# | `class LoiRieng(Exception):` | tự định nghĩa một loại lỗi mới kế thừa `Exception`, dùng `raise` và `except` như lỗi có sẵn | `class LoiDenChay(Exception):` / `    pass` |
#
# #### ⚠️ Lỗi hay gặp
#
# - Lớp con có `__init__` riêng mà quên gọi `super().__init__(...)` thì các thuộc tính lớp cha
#   gán trong `__init__` của nó không tồn tại, đọc ra báo `AttributeError`.
# - Gọi `super().__init__(...)` thiếu tham số mà lớp cha cần thì báo `TypeError`.
# - Gọi `super().__init__(...)` trước, gán phần riêng của lớp con sau, để lớp cha không ghi đè
#   lên giá trị lớp con vừa gán.
# - `type(obj) == Cha` là `False` với object của lớp con. Muốn hỏi "có phải một `Cha` không" thì
#   dùng `isinstance(obj, Cha)`.
# - Class lỗi tự định nghĩa phải kế thừa `Exception`. Không kế thừa thì `raise` báo
#   `TypeError: exceptions must derive from BaseException`.

# %%
# 💻 Ví dụ: hai class chép trùng code
class DenPhaDon:
    def __init__(self, vi_tri, cong_suat_w, che_do):
        self.vi_tri = vi_tri
        self.cong_suat_w = cong_suat_w
        self.che_do = che_do

    def dong_dien_a(self):
        return self.cong_suat_w / 12        # ắc quy 12 V


class DenXiNhanDon:
    def __init__(self, vi_tri, cong_suat_w, huong):
        self.vi_tri = vi_tri
        self.cong_suat_w = cong_suat_w
        self.huong = huong

    def dong_dien_a(self):
        return self.cong_suat_w / 12


print(DenPhaDon("truoc_trai", 60, "xa").dong_dien_a(), DenXiNhanDon("sau_phai", 21, "phai").dong_dien_a())    # 5.0 1.75

# %% [markdown]
# `vi_tri`, `cong_suat_w` và `dong_dien_a` bị viết hai lần. Đổi điện áp ắc quy sang 24 V là phải
# sửa ở hai chỗ, sót một chỗ là sai.

# %%
# 💻 Ví dụ: gom phần chung vào lớp cha
class Den:
    def __init__(self, vi_tri, cong_suat_w):
        self.vi_tri = vi_tri
        self.cong_suat_w = cong_suat_w

    def dong_dien_a(self):
        return self.cong_suat_w / 12

    def mo_ta(self):
        return f"den {self.vi_tri} {self.cong_suat_w} W"


class DenPhanh(Den):        # DenPhanh kế thừa Den
    pass


den_phanh = DenPhanh("sau_trai", 21)
print(den_phanh.vi_tri, den_phanh.dong_dien_a(), den_phanh.mo_ta())    # sau_trai 1.75 den sau_trai 21 W

# %% [markdown]
# `DenPhanh` không viết dòng nào, nhưng có đủ `__init__`, `dong_dien_a`, `mo_ta` lấy từ `Den`.

# %%
# 💻 Ví dụ: lớp con có phần riêng, gọi super().__init__
class DenPha(Den):
    def __init__(self, vi_tri, cong_suat_w, che_do):
        super().__init__(vi_tri, cong_suat_w)     # lớp cha gán vi_tri, cong_suat_w
        self.che_do = che_do                      # phần riêng của đèn pha


den_pha = DenPha("truoc_trai", 60, "xa")
print(den_pha.vi_tri, den_pha.che_do, den_pha.dong_dien_a())    # truoc_trai xa 5.0

# %% [markdown]
# Vết chạy dòng `den_pha = DenPha("truoc_trai", 60, "xa")`:
#
# | Bước | Python làm gì | Object có |
# |---|---|---|
# | 1 | tạo object rỗng kiểu `DenPha`, gọi `DenPha.__init__` | chưa có gì |
# | 2 | chạy `super().__init__(vi_tri, cong_suat_w)`: nhảy sang `Den.__init__`, cùng `self` đó | |
# | 3 | trong `Den.__init__`: gán `self.vi_tri`, `self.cong_suat_w` | `vi_tri`, `cong_suat_w` |
# | 4 | `Den.__init__` xong, quay lại `DenPha.__init__`, gán `self.che_do` | thêm `che_do` |
# | 5 | gán object vào `den_pha` | đủ 3 thuộc tính |

# %%
# 💻 Ví dụ: quên super().__init__
class DenPhaQuenSuper(Den):
    def __init__(self, vi_tri, cong_suat_w, che_do):
        self.che_do = che_do              # quên super().__init__(...)


d = DenPhaQuenSuper("truoc_phai", 60, "gan")
print(d.che_do)
# print(d.vi_tri)   # Bỏ dấu # để thấy lỗi AttributeError

# %% [markdown]
# `Den.__init__` không được gọi, nên `vi_tri` và `cong_suat_w` chưa bao giờ được gán.

# %%
# 💻 Ví dụ: ghi đè phương thức
class DenXiNhan(Den):
    def __init__(self, vi_tri, cong_suat_w, huong):
        super().__init__(vi_tri, cong_suat_w)
        self.huong = huong

    def mo_ta(self):                                       # ghi đè mo_ta của Den
        return f"xi nhan {self.huong} {self.cong_suat_w} W"


print(Den("noi_that", 5).mo_ta())                          # den noi_that 5 W
print(DenXiNhan("sau_phai", 21, "phai").mo_ta())           # xi nhan phai 21 W

# %% [markdown]
# Cùng tên `mo_ta`, object `DenXiNhan` chạy bản của `DenXiNhan`, object `Den` chạy bản của `Den`.

# %%
# 💻 Ví dụ: mở rộng bằng super().mo_ta()
class DenPha(Den):
    def __init__(self, vi_tri, cong_suat_w, che_do):
        super().__init__(vi_tri, cong_suat_w)
        self.che_do = che_do

    def mo_ta(self):
        return super().mo_ta() + f", che do {self.che_do}"    # dùng bản của lớp cha rồi nối thêm


print(DenPha("truoc_trai", 60, "xa").mo_ta())    # den truoc_trai 60 W, che do xa

# %% [markdown]
# Phần "den truoc_trai 60 W" do `Den.mo_ta` viết, `DenPha` chỉ nối thêm chế độ. Sửa câu mô tả chung
# thì chỉ sửa ở `Den`.

# %%
# 💻 Ví dụ: isinstance, issubclass và type
den_pha = DenPha("truoc_trai", 60, "xa")
print(isinstance(den_pha, DenPha), isinstance(den_pha, Den), isinstance(den_pha, DenXiNhan))    # True True False
print(issubclass(DenPha, Den), type(den_pha) == Den)                                             # True False

# %% [markdown]
# Đèn pha là một đèn, nên `isinstance(den_pha, Den)` là `True`. Còn `type(den_pha)` chính xác là
# `DenPha`, khác `Den`.

# %%
# 💻 Ví dụ: kế thừa nhiều đời
class DenPhaLed(DenPha):
    def dong_dien_a(self):
        return super().dong_dien_a() / 3      # đèn LED tốn điện bằng 1/3


led = DenPhaLed("truoc_phai", 60, "gan")
print(led.mo_ta(), round(led.dong_dien_a(), 2), isinstance(led, Den))    # den truoc_phai 60 W, che do gan 1.67 True

# %% [markdown]
# Gọi `led.mo_ta()`, Python tìm `mo_ta` ở `DenPhaLed`, không có thì lên `DenPha`, thấy thì chạy. Thứ
# tự tìm luôn là từ lớp con lên dần tới lớp cha xa nhất.

# %%
# 💻 Ví dụ: các lỗi có sẵn cũng là một cây kế thừa
print(issubclass(ValueError, Exception), issubclass(ZeroDivisionError, ArithmeticError))    # True True
try:
    float("N/A")
except Exception as loi:              # Exception là lớp cha của ValueError
    print(type(loi).__name__, "->", loi)

# %% [markdown]
# `except Exception` bắt được `ValueError` vì `ValueError` là con của `Exception`, cùng quy tắc
# `isinstance` ở trên.

# %%
# 💻 Ví dụ: tự định nghĩa một loại lỗi
class LoiDenChay(Exception):          # loại lỗi mới, kế thừa Exception
    pass


def kiem_tra_den(dong_dien_a):
    if dong_dien_a == 0:
        raise LoiDenChay("bong den khong co dong dien, co the da chay")
    return "OK"


for dong_dien in [1.75, 0]:
    try:
        print(kiem_tra_den(dong_dien))
    except LoiDenChay as loi:
        print("canh bao:", loi)

# %% [markdown]
# Nơi gọi bắt đúng loại `LoiDenChay`, không lẫn với `ValueError` hay lỗi khác.

# %%
# 💻 Ví dụ: lỗi tự định nghĩa vẫn là một Exception
try:
    kiem_tra_den(0)
except ValueError:
    print("khong chay toi day")
except Exception as loi:
    print(type(loi).__name__, isinstance(loi, Exception))    # LoiDenChay True

# %% [markdown]
# `LoiDenChay` không phải con của `ValueError` nên khối đầu bị bỏ qua, khối `except Exception` bắt được.

# %% [markdown]
# ### 🎯 Bài tập 1.1 — Lớp CamBien và lớp con CamBienKhoangCach
#
# **Đầu vào:** bộ chấm tự tạo object của hai class và gọi phương thức. Bạn không cần tạo object.
#
# **Bạn viết:** hai class.
#
# - `CamBien`:
#   - `__init__(self, ten, tan_so_hz)`: lưu hai thuộc tính `ten`, `tan_so_hz`.
#   - `chu_ky_s()`: thời gian giữa hai lần đo, $T = \dfrac{1}{f}$, trong đó $f$ là `tan_so_hz`.
#   - `mo_ta()`: trả về `"{ten} {tan_so_hz} Hz"`.
# - `CamBienKhoangCach(CamBien)`:
#   - `__init__(self, ten, tan_so_hz, tam_toi_da_m)`: gọi `super().__init__(ten, tan_so_hz)`, rồi
#     lưu thêm `tam_toi_da_m`.
#   - ghi đè `mo_ta()`: dùng `super().mo_ta()` rồi nối thêm `", tam {tam_toi_da_m} m"`.
#   - `trong_tam(kc)`: `True` khi `kc` nằm trong khoảng 0.1 đến `tam_toi_da_m` (tính cả hai đầu).
#   - **không** viết lại `chu_ky_s`, dùng của lớp cha.
#
# **Đầu ra:** giá trị các phương thức trả về.
#
# **Ví dụ:**
#
# | Lời gọi | Kết quả |
# |---|---|
# | `CamBien("imu", 50).chu_ky_s()` | `0.02` |
# | `CamBien("imu", 50).mo_ta()` | `"imu 50 Hz"` |
# | `lidar = CamBienKhoangCach("lidar_truoc", 20, 12.0)` rồi `lidar.chu_ky_s()` | `0.05` |
# | `lidar.mo_ta()` | `"lidar_truoc 20 Hz, tam 12.0 m"` |
# | `lidar.trong_tam(15.5)` | `False` |
# | `isinstance(lidar, CamBien)` | `True` |
#
# **Bộ chấm:** 12 kịch bản, gồm cả kiểm tra `CamBienKhoangCach` có kế thừa `CamBien`, không viết
# lại `chu_ky_s`, và hai đầu tầm đo `12.0`, `0.05`.

# %%
class CamBien:
    def __init__(self, ten, tan_so_hz):
        # TODO
        pass

    def chu_ky_s(self):
        # TODO
        pass

    def mo_ta(self):
        # TODO
        pass


class CamBienKhoangCach:   # TODO: sửa dòng này để kế thừa CamBien
    def __init__(self, ten, tan_so_hz, tam_toi_da_m):
        # TODO: gọi super().__init__(...), rồi lưu tam_toi_da_m
        pass

    def mo_ta(self):
        # TODO: dùng super().mo_ta() rồi nối thêm
        pass

    def trong_tam(self, kc):
        # TODO
        pass


# %%
kiem_tra_1_1(CamBien, CamBienKhoangCach)

# %% [markdown]
# ### 🎯 Bài tập 1.2 — Lỗi tự định nghĩa
#
# **Đầu vào:** tham số `o` (str) là một ô khoảng cách, do bộ chấm tự truyền vào. Bạn không cần
# khai báo dữ liệu.
#
# **Bạn viết:**
#
# - class `LoiNgoaiTam` kế thừa `Exception` (thân class chỉ cần `pass`).
# - hàm `doc_khoang_cach(o)`: ép `o` sang `float`. Ô hỏng thì cứ để `ValueError` của `float` tự
#   báo, không bắt. Đọc được số nhưng ngoài khoảng 0.1 đến 12.0 m thì
#   `raise LoiNgoaiTam(f"khoang cach {kc} m ngoai tam")`.
#
# **Đầu ra:** hợp lệ thì trả về số `float`. Ô hỏng thì gây `ValueError`, ngoài tầm thì gây
# `LoiNgoaiTam`.
#
# **Ví dụ:**
#
# | Lời gọi | Kết quả |
# |---|---|
# | `doc_khoang_cach("8.2")` | `8.2` |
# | `doc_khoang_cach("12.0")` | `12.0` |
# | `doc_khoang_cach("N/A")` | `ValueError` |
# | `doc_khoang_cach("-3")` | `LoiNgoaiTam` |
# | `issubclass(LoiNgoaiTam, Exception)` | `True` |
#
# **Bộ chấm:** gọi hàm 6 lần, so loại lỗi gây ra; rồi kiểm tra `LoiNgoaiTam` có kế thừa
# `Exception`.

# %%
class LoiNgoaiTam:   # TODO: sửa dòng này để kế thừa Exception
    pass


def doc_khoang_cach(o):
    # TODO: float(o); ngoài 0.1 - 12.0 thì raise LoiNgoaiTam(...); hợp lệ thì return
    pass  # Bỏ pass khi hoàn thiện hàm


# %%
kiem_tra_1_2(LoiNgoaiTam, doc_khoang_cach)

# %% [markdown]
# ---
# ## Bài 2 — Đa hình và kết hợp
#
# Đa hình: một dòng code gọi `x.mo_ta()` chạy đúng bản của class mà `x` thuộc về. Nhờ vậy một
# vòng `for` xử lý được cả list gồm nhiều loại object. Kết hợp: một object giữ object khác làm
# thuộc tính, quan hệ "có một": xe **có một** bộ pin.
#
# #### 📖 Cú pháp
#
# | Cú pháp | Nghĩa | Ví dụ |
# |---|---|---|
# | đa hình | nhiều class có phương thức cùng tên, một lời gọi `x.ten()` chạy đúng bản của class mà `x` thuộc về | `for d in cac_den: d.mo_ta()` |
# | `self.ten()` trong lớp cha | phương thức lớp cha gọi một phương thức mà lớp con ghi đè. Gọi qua object lớp con thì bản lớp con chạy | `return [x for x in ds if self.giu(x)]` |
# | `raise NotImplementedError` | đặt trong phương thức lớp cha để báo "lớp con phải tự viết phương thức này" | `raise NotImplementedError("lop con phai viet giu")` |
# | kết hợp (composition) | một thuộc tính của object là một object khác. "Là một" thì kế thừa, "có một" thì kết hợp | `self.den_pha = DenPha("truoc", 60, "gan")` |
# | `{k: v for x in ds}` | dict comprehension: tạo dict mới bằng một vòng `for` viết gọn | `{d.vi_tri: d.cong_suat_w for d in cac_den}` |
#
# #### ⚠️ Lỗi hay gặp
#
# - Lớp con gõ sai tên phương thức cần ghi đè (`doc_dong` thành `doc_dongg`) thì không ghi đè gì cả,
#   bản của lớp cha vẫn chạy và báo `NotImplementedError`.
# - Kế thừa sai quan hệ: `class XeDien(BoPin)` nghĩa là "xe điện là một bộ pin". Xe **có** pin thì
#   dùng kết hợp `self.pin = BoPin(...)`.
# - Đọc thuộc tính qua object bên trong phải đi đủ hai bước: `xe.pin.muc_pct()`, không phải
#   `xe.muc_pct()`.

# %%
# 💻 Ví dụ: một vòng for, nhiều loại đèn
cac_den = [Den("noi_that", 5), DenPha("truoc_trai", 60, "xa"), DenXiNhan("sau_phai", 21, "phai")]
for d in cac_den:
    print(d.mo_ta())

# %% [markdown]
# Không cần `if` hỏi từng đèn thuộc loại nào: mỗi object tự biết bản `mo_ta` của nó.

# %%
# 💻 Ví dụ: hàm nhận bất kỳ object nào có mo_ta
class Coi:                              # không kế thừa Den
    def mo_ta(self):
        return "coi xe 110 dB"


def in_bao_cao(cac_thiet_bi):
    for tb in cac_thiet_bi:
        print("-", tb.mo_ta())


in_bao_cao([DenPhanh("sau_trai", 21), Coi()])

# %% [markdown]
# `in_bao_cao` chỉ cần mỗi phần tử có phương thức `mo_ta`, không cần chúng chung lớp cha.

# %%
# 💻 Ví dụ: lớp cha viết khung, lớp con điền chi tiết
class BoLoc:
    def loc(self, ds):
        return [x for x in ds if self.giu(x)]      # gọi giu(), lớp con sẽ viết

    def giu(self, x):
        raise NotImplementedError("lop con phai viet giu")


class LocDuong(BoLoc):
    def giu(self, x):
        return x > 0


class LocTrongTamLidar(BoLoc):
    def giu(self, x):
        return 0.1 <= x <= 12.0


do_tho = [8.2, -3.0, 0.0, 15.5, 4.1]
print(LocDuong().loc(do_tho), LocTrongTamLidar().loc(do_tho))    # [8.2, 15.5, 4.1] [8.2, 4.1]

# %% [markdown]
# `loc` chỉ viết một lần ở `BoLoc`. Trong đó `self.giu(x)` chạy bản `giu` của lớp con đang dùng, nên
# mỗi lớp con chỉ cần viết một phương thức ngắn.

# %%
# 💻 Ví dụ: lớp con quên viết phương thức
# BoLoc().loc([1, 2])   # Bỏ dấu # để thấy lỗi NotImplementedError

# %% [markdown]
# Dùng thẳng `BoLoc` (hoặc lớp con quên viết `giu`) thì lỗi nói rõ phải viết gì.

# %%
# 💻 Ví dụ: lớp con ghi đè thuộc tính class
class BaoCaoDo:
    DON_VI = "m"

    def __init__(self, gia_tri):
        self.gia_tri = gia_tri

    def in_ra(self):
        return f"{self.gia_tri} {self.DON_VI}"       # self.DON_VI: lớp con ghi đè được


class BaoCaoDoCm(BaoCaoDo):
    DON_VI = "cm"


print(BaoCaoDo(8.2).in_ra(), BaoCaoDoCm(820).in_ra())    # 8.2 m 820 cm

# %% [markdown]
# `in_ra` đọc `self.DON_VI`, Python tìm từ lớp con lên, nên `BaoCaoDoCm` dùng `"cm"` mà không viết
# lại `in_ra`.

# %%
# 💻 Ví dụ: kết hợp, xe có đèn
class XeCoDen:
    def __init__(self, bien_so):
        self.bien_so = bien_so
        self.den_pha = DenPha("truoc", 60, "gan")     # xe CÓ MỘT đèn pha
        self.den_phanh = DenPhanh("sau", 21)          # và CÓ MỘT đèn phanh

    def tong_dong_dien_a(self):
        return self.den_pha.dong_dien_a() + self.den_phanh.dong_dien_a()


xe = XeCoDen("30A-123")
print(xe.den_pha.mo_ta(), "|", xe.tong_dong_dien_a())    # den truoc 60 W, che do gan | 6.75

# %% [markdown]
# `xe.den_pha` là một object `DenPha` đầy đủ, gọi tiếp được `.mo_ta()`. Phương thức của xe nhờ các
# object bên trong làm việc.
#
# Câu hỏi để chọn cách viết:
#
# | Câu nói đúng | Cách viết |
# |---|---|
# | "Đèn pha **là một** đèn" | kế thừa: `class DenPha(Den):` |
# | "Xe **có một** đèn pha" | kết hợp: `self.den_pha = DenPha(...)` |
# | "Xe điện **là một** xe" | kế thừa: `class XeDien(Xe):` |
# | "Xe điện **có một** bộ pin" | kết hợp: `self.pin = BoPin(...)` |

# %%
# 💻 Ví dụ: dict comprehension
cac_den = [DenPha("truoc_trai", 60, "xa"), DenPhanh("sau_trai", 21), DenXiNhan("sau_phai", 21, "phai")]
cong_suat = {d.vi_tri: d.cong_suat_w for d in cac_den}
print(cong_suat)    # {'truoc_trai': 60, 'sau_trai': 21, 'sau_phai': 21}

# %% [markdown]
# Mỗi vòng thêm một cặp khoá, giá trị, giống vòng `for` gán `cong_suat[d.vi_tri] = d.cong_suat_w`.

# %% [markdown]
# ### 📡 Bài tập 2.1 — Ba nguồn dữ liệu
#
# Xe có nhiều cảm biến, mỗi cảm biến ghi file theo định dạng riêng. Phần mở file, bỏ tiêu đề,
# duyệt dòng thì giống nhau, chỉ cách đọc một dòng là khác. Lớp cha `NguonDuLieu` trong ô dưới đã
# viết sẵn phần giống nhau.
#
# **Đầu vào:** ô dưới có sẵn lớp cha `NguonDuLieu` (không sửa):
#
# - `__init__(self, ten, duong_dan)`: lưu tên nguồn và đường dẫn file.
# - `BO_TIEU_DE = True`: file có dòng tiêu đề cần bỏ.
# - `doc_file()`: mở file, bỏ dòng tiêu đề nếu `BO_TIEU_DE` là `True`, gọi `self.doc_dong(dong)`
#   cho từng dòng, giữ các giá trị khác `None`, trả về list.
# - `doc_dong(dong)`: chỉ `raise NotImplementedError`, lớp con phải viết.
#
# Bộ chấm tự tạo object và tự truyền từng dòng. Bạn không cần mở file.
#
# **Bạn viết:** ba lớp con của `NguonDuLieu`, mỗi lớp chỉ ghi đè `doc_dong(dong)`:
#
# | Lớp | File | `doc_dong(dong)` trả về |
# |---|---|---|
# | `NguonLidar` | `data/khoang_cach_truoc.csv`, cột `thoi_gian_s,khoang_cach_cm` | khoảng cách đổi sang mét (`float`). Ô trống hoặc `0.0` (mất tín hiệu) thì trả `None` |
# | `NguonObd` | `data/obd.csv`, cột `thoi_gian_s,toc_do_kmh,rpm,muc_pin_pct` | tốc độ, kiểu `int` |
# | `NguonGps` | `data/gps.nmea`, **không có dòng tiêu đề** | mã fix (`int`, cột 6) của câu `$GNGGA`. Câu khác trả `None` |
#
# `NguonGps` còn phải đặt thuộc tính class `BO_TIEU_DE = False`.
#
# **Đầu ra:** `doc_dong` trả giá trị như bảng trên. `doc_file()` (của lớp cha) trả list các giá trị.
#
# **Ví dụ:**
#
# | Lời gọi | Kết quả |
# |---|---|
# | `NguonLidar("lidar", "").doc_dong("113.05,694.5\n")` | `6.945` |
# | `NguonLidar("lidar", "").doc_dong("6.70,0.0\n")` | `None` |
# | `NguonObd("obd", "").doc_dong("113.00,29,1829,15.1\n")` | `29` |
# | `NguonGps("gps", "").doc_dong("$GNRMC,165940.00,A,...")` | `None` |
# | `len(NguonLidar("lidar", "data/khoang_cach_truoc.csv").doc_file())` | `3557` |
#
# **Bộ chấm:** 12 kịch bản: kiểm tra cả ba lớp kế thừa `NguonDuLieu`, gọi `doc_dong` với từng loại
# dòng, đọc `BO_TIEU_DE`, rồi chạy `doc_file()` trên cả ba file thật.

# %%
# ---------- Dữ liệu cho sẵn, không sửa ----------
class NguonDuLieu:
    BO_TIEU_DE = True

    def __init__(self, ten, duong_dan):
        self.ten = ten
        self.duong_dan = duong_dan

    def doc_dong(self, dong):
        raise NotImplementedError("lop con phai viet doc_dong")

    def doc_file(self):
        ket_qua = []
        with open(self.duong_dan) as f:
            if self.BO_TIEU_DE:
                next(f)
            for dong in f:
                gia_tri = self.doc_dong(dong)      # chạy bản doc_dong của lớp con
                if gia_tri is not None:
                    ket_qua.append(gia_tri)
        return ket_qua


# ---------- Chỗ bạn viết ----------
class NguonLidar(NguonDuLieu):
    def doc_dong(self, dong):
        # TODO
        pass


class NguonObd(NguonDuLieu):
    def doc_dong(self, dong):
        # TODO
        pass


class NguonGps(NguonDuLieu):
    # TODO: đặt BO_TIEU_DE = False
    def doc_dong(self, dong):
        # TODO
        pass


# %%
kiem_tra_2_1(NguonLidar, NguonObd, NguonGps)

# %% [markdown]
# ### 📡 Bài tập 2.2 — Đếm giá trị theo nguồn
#
# **Đầu vào:** list `cac_nguon` gồm ba object nguồn của bài 2.1, đã khai báo sẵn trong ô dưới
# (không sửa). Biến kết quả đã khởi tạo sẵn là `None`.
#
# **Bạn viết:** một dòng dict comprehension duyệt `cac_nguon`, gọi `doc_file()` của từng nguồn.
#
# **Đầu ra:** biến `so_mau_theo_nguon` (dict): khoá là `ten` của nguồn, giá trị là số phần tử
# `doc_file()` trả về.
#
# **Ví dụ:** với hai nguồn tên `"a"`, `"b"` mà `doc_file()` lần lượt trả về list 3 và 5 phần tử thì
# `so_mau_theo_nguon = {"a": 3, "b": 5}`. Trên dữ liệu thật, nguồn `"lidar"` có `3557` giá trị.
#
# **Bộ chấm:** so `so_mau_theo_nguon` với số giá trị đếm thẳng từ ba file.

# %%
# ---------- Dữ liệu cho sẵn, không sửa ----------
cac_nguon = [
    NguonLidar("lidar", "data/khoang_cach_truoc.csv"),
    NguonObd("obd", "data/obd.csv"),
    NguonGps("gps", "data/gps.nmea"),
]

so_mau_theo_nguon = None     # TODO

# ---------- Chỗ bạn viết ----------


# %%
kiem_tra_2_2(so_mau_theo_nguon)

# %% [markdown]
# ### 🎯 Bài tập 2.3 — Xe điện có pin
#
# **Đầu vào:** ô dưới có sẵn hai class (không sửa):
#
# - `XeVD(bien_so)`: thuộc tính `bien_so`, `odo_km` (bắt đầu từ 0), phương thức
#   `ghi_quang_duong(km)` cộng `km` vào `odo_km`.
# - `BoPin(dung_luong_kwh)`: thuộc tính `dung_luong_kwh`, `con_lai_kwh` (bắt đầu đầy), phương thức
#   `muc_pct()` trả phần trăm còn lại (làm tròn 1 chữ số), `tieu_thu(kwh)` trừ năng lượng, không đủ thì
#   trả `False` và không trừ.
#
# Bộ chấm tự tạo `XeDien(...)` và gọi phương thức. Bạn không cần tạo object.
#
# **Bạn viết:** class `XeDien` kế thừa `XeVD` (xe điện **là một** xe) và có một `BoPin` (xe điện
# **có một** bộ pin):
#
# - `__init__(self, bien_so, dung_luong_kwh, kwh_moi_km=0.15)`: gọi `super().__init__(bien_so)`, tạo
#   `self.pin = BoPin(dung_luong_kwh)`, lưu `kwh_moi_km`.
# - `di(km)`: năng lượng cần là $E = d \times e$, trong đó $d$ là `km`, $e$ là `kwh_moi_km`. Gọi
#   `self.pin.tieu_thu(E)`: được thì gọi `self.ghi_quang_duong(km)` và trả `True`; không đủ pin thì trả
#   `False`, odo giữ nguyên.
# - `muc_pin()`: trả `self.pin.muc_pct()`.
#
# **Đầu ra:** `True` hoặc `False` của `di`, giá trị `muc_pin()`, thuộc tính `odo_km`.
#
# **Ví dụ:**
#
# | Lời gọi | Kết quả |
# |---|---|
# | `xe = XeDien("30A-999", 60)` rồi `xe.muc_pin()` | `100.0` |
# | `xe.di(100)` | `True`, `xe.odo_km` là `100`, `xe.muc_pin()` là `75.0` |
# | tiếp `xe.di(500)` (cần 75 kWh, còn 45 kWh) | `False`, `xe.odo_km` vẫn là `100` |
# | `XeDien("30A-888", 50, 0.2).di(50)` rồi `muc_pin()` | `True`, `80.0` |
#
# **Bộ chấm:** 6 kịch bản, gồm kiểm tra `XeDien` kế thừa `XeVD` và `xe.pin` là một `BoPin`.

# %%
# ---------- Dữ liệu cho sẵn, không sửa ----------
class XeVD:
    def __init__(self, bien_so):
        self.bien_so = bien_so
        self.odo_km = 0

    def ghi_quang_duong(self, km):
        self.odo_km += km


class BoPin:
    def __init__(self, dung_luong_kwh):
        self.dung_luong_kwh = dung_luong_kwh
        self.con_lai_kwh = dung_luong_kwh

    def muc_pct(self):
        return round(self.con_lai_kwh / self.dung_luong_kwh * 100, 1)

    def tieu_thu(self, kwh):
        if kwh > self.con_lai_kwh:
            return False
        self.con_lai_kwh -= kwh
        return True


# ---------- Chỗ bạn viết ----------
class XeDien:   # TODO: sửa dòng này để kế thừa XeVD
    def __init__(self, bien_so, dung_luong_kwh, kwh_moi_km=0.15):
        # TODO
        pass

    def di(self, km):
        # TODO
        pass

    def muc_pin(self):
        # TODO
        pass


# %%
kiem_tra_2_3(XeDien)

# %% [markdown]
# ---
# ## Bài 3 — Stack, Queue và deque
#
# Hai cách lấy phần tử ra khỏi một dãy đang chờ:
#
# - **Stack** (ngăn xếp): vào sau ra trước, như chồng đĩa, lấy cái trên cùng. Dùng cho hoàn tác lệnh,
#   quay lại bước trước.
# - **Queue** (hàng đợi): vào trước ra trước, như xe xếp hàng qua trạm thu phí. Dùng cho lệnh chờ xử
#   lý, waypoint lần lượt, luồng dữ liệu cảm biến.
#
# #### 📖 Cú pháp
#
# | Cú pháp | Nghĩa | Ví dụ |
# |---|---|---|
# | `ds.append(x)` + `ds.pop()` | dùng `list` làm stack: đẩy vào cuối, lấy ra từ cuối (vào sau ra trước) | `lich_su.pop()` |
# | `ds[-1]` | xem phần tử trên cùng của stack mà không lấy ra | `lich_su[-1]` |
# | `from collections import deque` | nạp kiểu `deque` (hàng đợi hai đầu) từ thư viện chuẩn | |
# | `q.append(x)` + `q.popleft()` | dùng `deque` làm queue: đẩy vào cuối, lấy ra từ đầu (vào trước ra trước) | `q.popleft()` |
# | `deque(maxlen=n)` | `deque` giữ tối đa `n` phần tử, thêm vào khi đầy thì phần tử cũ nhất tự bị bỏ | `cua_so = deque(maxlen=5)` |
# | `len(ds)` | số phần tử đang có, dùng cho cả `list` và `deque` | `len(cua_so) == 5` |
# | `if ds:` / `if not ds:` | `list`, `deque` rỗng được coi là sai, có phần tử là đúng | `while q:` |
# | `IndexError` | `pop()`, `popleft()` hay `ds[-1]` trên cấu trúc rỗng | `[].pop()` |
# | `" -> ".join(ds)` | nối các chuỗi trong `ds` thành một chuỗi, chèn `" -> "` vào giữa | `" -> ".join(["A", "B"])` → `"A -> B"` |
#
# #### ⚠️ Lỗi hay gặp
#
# - `list.pop(0)` lấy được phần tử đầu, nhưng mọi phần tử còn lại phải dịch lên một chỗ, rất chậm
#   với dữ liệu lớn. Queue thì dùng `deque` và `popleft()`.
# - Nhầm `pop()` (lấy cuối, cho stack) với `popleft()` (lấy đầu, cho queue) thì thứ tự ra bị ngược.
# - Lấy ra từ cấu trúc rỗng báo `IndexError`. Kiểm tra trước bằng `if ds:`.
# - `join` chỉ nối được chuỗi. List có số thì đổi trước: `" -> ".join([str(x) for x in ds])`.

# %%
# 💻 Ví dụ: stack bằng list
lich_su = []
lich_su.append("GIU_LAN")
lich_su.append("DOI_LAN_TRAI")
lich_su.append("TANG_TOC")
print(lich_su.pop(), lich_su)    # TANG_TOC ['GIU_LAN', 'DOI_LAN_TRAI']

# %% [markdown]
# Vết chạy `lich_su`:
#
# | Bước | Lệnh | Nội dung sau lệnh |
# |---|---|---|
# | 1 | `append("GIU_LAN")` | `["GIU_LAN"]` |
# | 2 | `append("DOI_LAN_TRAI")` | `["GIU_LAN", "DOI_LAN_TRAI"]` |
# | 3 | `append("TANG_TOC")` | `["GIU_LAN", "DOI_LAN_TRAI", "TANG_TOC"]` |
# | 4 | `pop()` → `"TANG_TOC"` | `["GIU_LAN", "DOI_LAN_TRAI"]` |
#
# Lệnh vào sau cùng ra trước.

# %%
# 💻 Ví dụ: xem đỉnh stack và kiểm tra rỗng
print(lich_su[-1], len(lich_su))    # DOI_LAN_TRAI 2
rong = []
if not rong:
    print("stack rong, khong co gi de lay")
# rong.pop()   # Bỏ dấu # để thấy lỗi IndexError

# %% [markdown]
# `[-1]` chỉ xem, không lấy ra. Trước khi `pop` thì kiểm tra rỗng bằng `if`.

# %%
# 💻 Ví dụ: queue bằng deque
from collections import deque

hang_doi = deque()
hang_doi.append("LENH_RE_TRAI")
hang_doi.append("LENH_TANG_TOC")
hang_doi.append("LENH_BAT_DEN")
while hang_doi:
    print("dang thuc thi:", hang_doi.popleft())

# %% [markdown]
# Vết chạy `hang_doi`:
#
# | Bước | Lệnh | Nội dung sau lệnh |
# |---|---|---|
# | 1–3 | ba lần `append` | `["LENH_RE_TRAI", "LENH_TANG_TOC", "LENH_BAT_DEN"]` |
# | 4 | `popleft()` → `"LENH_RE_TRAI"` | `["LENH_TANG_TOC", "LENH_BAT_DEN"]` |
# | 5 | `popleft()` → `"LENH_TANG_TOC"` | `["LENH_BAT_DEN"]` |
# | 6 | `popleft()` → `"LENH_BAT_DEN"` | `[]`, vòng `while` dừng |
#
# Lệnh vào trước được thực thi trước.

# %%
# 💻 Ví dụ: list.pop(0) chậm hơn deque.popleft()
import time

n = 30000
ds = list(range(n))
bat_dau = time.perf_counter()
while ds:
    ds.pop(0)
print("list.pop(0):", round(time.perf_counter() - bat_dau, 3), "giay")

q = deque(range(n))
bat_dau = time.perf_counter()
while q:
    q.popleft()
print("deque.popleft():", round(time.perf_counter() - bat_dau, 3), "giay")

# %% [markdown]
# Số đo khác nhau giữa các máy, nhưng `deque` luôn nhanh hơn nhiều, và càng nhiều phần tử thì càng
# chênh.

# %%
# 💻 Ví dụ: kiểm tra ngoặc cân bằng bằng stack
def ngoac_can_bang(chuoi):
    ngan_xep = []
    for ky_tu in chuoi:
        if ky_tu == "(":
            ngan_xep.append(ky_tu)
        elif ky_tu == ")":
            if not ngan_xep:         # gặp ")" mà không còn "(" nào để ghép
                return False
            ngan_xep.pop()
    return len(ngan_xep) == 0        # còn "(" chưa được ghép thì không cân bằng


print(ngoac_can_bang("(())"), ngoac_can_bang("(()"), ngoac_can_bang("())"))    # True False False

# %% [markdown]
# Vết chạy với `"(()"`:
#
# | Ký tự | Việc | `ngan_xep` sau đó |
# |---|---|---|
# | `(` | đẩy vào | `["("]` |
# | `(` | đẩy vào | `["(", "("]` |
# | `)` | lấy ra một `(` | `["("]` |
# | hết chuỗi | còn một `(` chưa ghép | trả `False` |

# %%
# 💻 Ví dụ: deque(maxlen) tự bỏ phần tử cũ
cua_so = deque(maxlen=3)
for kc in [8.2, 8.0, 7.6, 7.1, 6.5]:
    cua_so.append(kc)
    print(list(cua_so))

# %% [markdown]
# Từ lần thêm thứ tư, `deque` đã đầy 3 phần tử, nên phần tử cũ nhất bị bỏ khỏi đầu.

# %%
# 💻 Ví dụ: trung bình 3 lần đo gần nhất
toc_do_tho = [40, 41, 39, 60, 40, 41]       # 60 là một lần đo nhiễu
cua_so = deque(maxlen=3)
for v in toc_do_tho:
    cua_so.append(v)
    print(v, round(sum(cua_so) / len(cua_so), 1))

# %% [markdown]
# Lần đo nhiễu `60` chỉ kéo trung bình lên khoảng `46.7`, thay vì nhảy thẳng lên `60`. Đây là bộ lọc
# trung bình trượt, cách đơn giản nhất để giảm nhiễu cảm biến.

# %%
# 💻 Ví dụ: in stack thành chuỗi bằng join
print(" -> ".join(["GIU_LAN", "DOI_LAN_TRAI", "TANG_TOC"]))    # GIU_LAN -> DOI_LAN_TRAI -> TANG_TOC

# %% [markdown]
# `" -> "` là chuỗi chèn vào giữa các phần tử, đứng trước dấu chấm.

# %% [markdown]
# ### 🎯 Bài tập 3.1 — Đảo ngược bằng Stack
#
# **Đầu vào:** tham số `danh_sach` (list) do bộ chấm tự truyền vào. Bạn không cần khai báo dữ liệu.
#
# **Bạn viết:** hàm `dao_nguoc_bang_stack(danh_sach)`: đẩy lần lượt mọi phần tử vào một list làm
# stack, rồi `pop()` từng phần tử ra list kết quả. Không dùng `danh_sach[::-1]` hay `reversed`.
#
# **Đầu ra:** list mới có thứ tự ngược lại.
#
# **Ví dụ:**
#
# | Lời gọi | Kết quả |
# |---|---|
# | `dao_nguoc_bang_stack([1, 2, 3])` | `[3, 2, 1]` |
# | `dao_nguoc_bang_stack(["a"])` | `["a"]` |
# | `dao_nguoc_bang_stack([])` | `[]` |
#
# **Bộ chấm:** gọi hàm 3 lần, đúng như bảng trên.

# %%
def dao_nguoc_bang_stack(danh_sach):
    # TODO: đẩy hết vào một stack (list), rồi pop() lần lượt ra list kết quả
    pass  # Bỏ pass khi hoàn thiện hàm


# %%
kiem_tra_3_1(dao_nguoc_bang_stack)

# %% [markdown]
# ### 🎯 Bài tập 3.2 — Điều hướng Waypoint bằng Queue
#
# **Đầu vào:** tham số `danh_sach_toa_do` (list các tuple `(x, y)`) do bộ chấm tự truyền vào. Bạn
# không cần khai báo dữ liệu.
#
# **Bạn viết:** hàm `dieu_huong_waypoint(danh_sach_toa_do)`: đưa các toạ độ vào một `deque`, rồi
# `popleft()` lần lượt, mỗi toạ độ tạo một thông báo theo đúng mẫu:
#
# ```
# f"Dang di chuyen toi toa do {toa_do}"
# ```
#
# **Đầu ra:** list các thông báo, toạ độ vào trước thì thông báo đứng trước.
#
# **Ví dụ:**
#
# | Lời gọi | Kết quả |
# |---|---|
# | `dieu_huong_waypoint([(0, 0), (1, 2)])` | `["Dang di chuyen toi toa do (0, 0)", "Dang di chuyen toi toa do (1, 2)"]` |
# | `dieu_huong_waypoint([])` | `[]` |
#
# **Bộ chấm:** gọi hàm 2 lần, đúng như bảng trên.

# %%
def dieu_huong_waypoint(danh_sach_toa_do):
    # TODO: đưa vào deque, popleft() lần lượt, tạo chuỗi thông báo theo mẫu
    pass  # Bỏ pass khi hoàn thiện hàm


# %%
kiem_tra_3_2(dieu_huong_waypoint)

# %% [markdown]
# ### 🎯 Bài tập 3.3 — Lịch sử lệnh có hoàn tác
#
# **Đầu vào:** bộ chấm tự tạo `LichSuLenh()` và gọi phương thức theo thứ tự ở cột Ví dụ. Bạn không
# cần tạo object.
#
# **Bạn viết:** class `LichSuLenh` dùng một `list` làm stack:
#
# - `__init__(self)`: tạo stack rỗng riêng cho object này.
# - `thuc_hien(lenh)`: đẩy `lenh` (chuỗi) vào stack.
# - `hoan_tac()`: lấy lệnh trên cùng ra và trả về nó. Stack rỗng thì trả `None`, không báo lỗi.
# - `lenh_hien_tai()`: trả lệnh trên cùng mà không lấy ra. Stack rỗng thì trả `None`.
# - `__str__()`: các lệnh từ cũ đến mới, nối bằng `" -> "`. Stack rỗng thì là chuỗi rỗng `""`.
#
# **Đầu ra:** giá trị các phương thức trả về và chuỗi của `str(ls)`.
#
# **Ví dụ:**
#
# | Lời gọi | Kết quả |
# |---|---|
# | `ls = LichSuLenh()`, `thuc_hien` lần lượt `"GIU_LAN"`, `"DOI_LAN_TRAI"`, `"TANG_TOC"`, rồi `str(ls)` | `"GIU_LAN -> DOI_LAN_TRAI -> TANG_TOC"` |
# | `ls.hoan_tac()` | `"TANG_TOC"` |
# | `ls.hoan_tac()` | `"DOI_LAN_TRAI"` |
# | `ls.lenh_hien_tai()` | `"GIU_LAN"` |
# | `LichSuLenh().hoan_tac()` | `None` |
#
# **Bộ chấm:** 6 kịch bản, gồm hoàn tác quá số lệnh đã có, và hai lịch sử không dùng chung stack.

# %%
class LichSuLenh:
    def __init__(self):
        # TODO
        pass

    def thuc_hien(self, lenh):
        # TODO
        pass

    def hoan_tac(self):
        # TODO: rỗng thì trả None
        pass

    def lenh_hien_tai(self):
        # TODO: rỗng thì trả None
        pass

    def __str__(self):
        # TODO: " -> ".join(...)
        pass


# %%
kiem_tra_3_3(LichSuLenh)

# %% [markdown]
# ### 📡 Bài tập 3.4 — Lọc nhiễu LiDAR bằng cửa sổ trượt
#
# Khi LiDAR mất tín hiệu, nó ghi khoảng cách `0.0`. Nếu bộ ra quyết định tin từng mẫu một, mỗi lần mất
# tín hiệu là một lần cảnh báo vật cản giả. Bài này đo xem lọc trung bình 5 mẫu gần nhất bớt được bao
# nhiêu cảnh báo.
#
# **Đầu vào:** file `data/khoang_cach_truoc.csv` (LiDAR 20 mẫu mỗi giây, cột
# `thoi_gian_s,khoang_cach_cm`). Bạn tự mở file. Hai biến kết quả đã khởi tạo sẵn là `None`.
#
# **Bạn viết:** đoạn code đọc từng dòng (bỏ dòng tiêu đề), và với mỗi dòng:
#
# 1. Ô khoảng cách trống thì bỏ qua dòng đó. Ô `0.0` thì **giữ lại**, coi là 0 m, đúng như cảm biến
#    báo.
# 2. Đổi sang mét. Mẫu `<= 5.0` m thì đếm vào `canh_bao_tho`.
# 3. `append` mẫu vào một `deque(maxlen=5)`. Khi `deque` đã đủ 5 mẫu và trung bình của chúng
#    `<= 5.0` m thì đếm vào `canh_bao_loc`.
#
# **Đầu ra:** hai biến `int`: `canh_bao_tho`, `canh_bao_loc`.
#
# **Ví dụ:** 7 mẫu (m) `12.0`, `12.0`, `0.0`, `12.0`, `12.0`, `4.0`, `3.5`: mẫu `0.0`, `4.0`, `3.5` cho
# `canh_bao_tho = 3`. Trung bình 5 mẫu gần nhất ở mẫu thứ 5, 6, 7 là `9.6`, `8.0`, `6.3`, đều lớn hơn
# 5.0, nên `canh_bao_loc = 0`.
#
# **Bộ chấm:** so hai biến với số đếm từ file. Trên cả chuyến xe, lọc xong còn ít cảnh báo hơn, và toàn
# bộ phần chênh là cảnh báo giả do mất tín hiệu.

# %%
canh_bao_tho = None    # TODO
canh_bao_loc = None    # TODO

# ---------- Chỗ bạn viết ----------
# Khung cú pháp:
# canh_bao_tho = 0
# canh_bao_loc = 0
# cua_so = deque(maxlen=5)
# with open("data/khoang_cach_truoc.csv") as f:
#     next(f)
#     for dong in f:
#         ...


# %%
kiem_tra_3_4(canh_bao_tho, canh_bao_loc)

# %% [markdown]
# ---
# ## Bài 4 — Danh sách liên kết (Linked list)
#
# Mỗi phần tử là một **node** giữ dữ liệu và một tham chiếu tới node kế tiếp, các node nối thành một
# chuỗi. Không có chỉ số để nhảy thẳng tới phần tử thứ `i`, phải đi lần lượt từ đầu. Đổi lại, thêm
# vào đầu chuỗi chỉ cần đổi một tham chiếu.
#
# #### 📖 Cú pháp
#
# | Cú pháp | Nghĩa | Ví dụ |
# |---|---|---|
# | `class Node` với `self.data`, `self.next = None` | một node: dữ liệu và tham chiếu tới node kế tiếp. `None` nghĩa là node cuối | `n = Node("WP1")` |
# | `a.next = b` | nối node `a` tới node `b` | `wp1.next = wp2` |
# | `head` | tham chiếu tới node đầu tiên. Danh sách rỗng thì `head` là `None` | `self.head = None` |
# | `hien_tai = head` rồi `while hien_tai:` | đi lần lượt qua các node, dừng khi gặp `None` | `while hien_tai:` |
# | `hien_tai = hien_tai.next` | tiến sang node kế tiếp | |
# | thêm vào đầu: `moi.next = head` rồi `head = moi` | node mới trỏ tới node đầu cũ, rồi trở thành node đầu | `ds.them_dau("XUAT_PHAT")` |
#
# #### ⚠️ Lỗi hay gặp
#
# - Vòng `while hien_tai:` quên dòng `hien_tai = hien_tai.next` thì lặp mãi trên cùng một node. Bấm
#   `Runtime > Interrupt execution` (hoặc nút ■ cạnh ô) để dừng.
# - Đọc `.data` hay `.next` của `None` báo `AttributeError: 'NoneType' object has no attribute ...`.
#   Danh sách rỗng thì kiểm tra `head is None` trước.
# - Thêm vào đầu mà gán `head = moi` trước `moi.next = head` thì `moi.next` trỏ vào chính nó, mất cả
#   chuỗi cũ.

# %%
# 💻 Ví dụ: thêm vào đầu một list thường
ds_thuong = [2, 3, 4]
ds_thuong.insert(0, 1)        # chèn vào đầu: [2, 3, 4] phải dịch sang phải trước
print(ds_thuong)              # [1, 2, 3, 4]

# %% [markdown]
# Với list 1 triệu phần tử, chèn một phần tử vào đầu là dịch 1 triệu phần tử. Linked list tránh việc
# dịch này.

# %%
# 💻 Ví dụ: node và cách nối
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None          # chưa nối với node nào


dau = Node("Khoi dong he thong")
node_2 = Node("Kiem tra ngoai vi")
node_3 = Node("San sang hoat dong")
dau.next = node_2                 # dau -> node_2
node_2.next = node_3              # node_2 -> node_3
print(dau.data, "|", dau.next.data, "|", dau.next.next.data)

# %% [markdown]
# `dau.next.next` đi qua hai tham chiếu để tới node thứ ba.

# %%
# 💻 Ví dụ: duyệt bằng con trỏ
hien_tai = dau
while hien_tai:
    print("trang thai:", hien_tai.data)
    hien_tai = hien_tai.next

# %% [markdown]
# Vết chạy con trỏ `hien_tai`:
#
# | Lượt | `hien_tai` trỏ vào | In ra | `hien_tai.next` |
# |---|---|---|---|
# | 1 | `dau` | `Khoi dong he thong` | `node_2` |
# | 2 | `node_2` | `Kiem tra ngoai vi` | `node_3` |
# | 3 | `node_3` | `San sang hoat dong` | `None` |
# | 4 | `None` | | vòng `while` dừng |

# %%
# 💻 Ví dụ: đếm số node
def dem_so_node(head):
    dem = 0
    hien_tai = head
    while hien_tai:
        dem += 1
        hien_tai = hien_tai.next
    return dem


print(dem_so_node(dau), dem_so_node(None))    # 3 0

# %% [markdown]
# Cùng cách duyệt, chỉ đổi việc làm ở mỗi node. Danh sách rỗng (`head` là `None`) cho `0`.

# %%
# 💻 Ví dụ: đi tới node cuối
hien_tai = dau
while hien_tai.next:              # dừng ở node có next là None
    hien_tai = hien_tai.next
print(hien_tai.data)              # San sang hoat dong

# %% [markdown]
# Điều kiện là `hien_tai.next` chứ không phải `hien_tai`, nên vòng dừng đúng tại node cuối. Muốn nối
# thêm node vào cuối thì gán vào `.next` của node này.

# %%
# 💻 Ví dụ: thêm vào đầu
moi = Node("Kiem tra pin")
moi.next = dau                    # node mới trỏ tới node đầu cũ
dau = moi                         # node mới thành node đầu
print(dem_so_node(dau), dau.data, "->", dau.next.data)    # 4 Kiem tra pin -> Khoi dong he thong

# %% [markdown]
# Chỉ hai phép gán, không node nào khác phải dịch chuyển.

# %%
# 💻 Ví dụ: quên tiến con trỏ
# hien_tai = dau
# while hien_tai:
#     print(hien_tai.data)        # quên hien_tai = hien_tai.next: lặp mãi
# Bỏ dấu # ở 3 dòng trên để thấy vòng lặp không dừng, rồi bấm Runtime > Interrupt execution

# %% [markdown]
# `hien_tai` không bao giờ đổi nên điều kiện `while` luôn đúng.

# %% [markdown]
# ### 🎯 Bài tập 4.1 — Danh sách liên kết đơn
#
# **Đầu vào:** class `Node` ở ô ví dụ phía trên (đã chạy). Bộ chấm tự tạo `DanhSachLienKet()` và gọi
# phương thức. Bạn không cần tạo object.
#
# **Bạn viết:** class `DanhSachLienKet` dùng `Node`:
#
# - `__init__(self)`: `self.head = None`.
# - `them_cuoi(data)`: tạo `Node(data)`. Danh sách rỗng thì node đó thành `head`. Không rỗng thì đi
#   tới node cuối rồi nối node mới vào `.next` của nó.
# - `duyet()`: đi từ `head`, gom `data` của mọi node vào một list theo thứ tự, rồi trả list đó.
#
# **Đầu ra:** list mà `duyet()` trả về.
#
# **Ví dụ:**
#
# | Lời gọi | Kết quả |
# |---|---|
# | `ds = DanhSachLienKet()`, `ds.them_cuoi("a")`, `ds.them_cuoi("b")`, `ds.them_cuoi("c")`, rồi `ds.duyet()` | `["a", "b", "c"]` |
# | `DanhSachLienKet().duyet()` | `[]` |
# | thêm mỗi `1` rồi `duyet()` | `[1]` |
#
# **Bộ chấm:** 3 kịch bản, đúng như bảng trên.

# %%
class DanhSachLienKet:
    def __init__(self):
        # TODO: self.head = None
        pass

    def them_cuoi(self, data):
        # TODO: tạo Node(data); rỗng thì làm head, không thì đi tới node cuối rồi nối vào
        pass

    def duyet(self):
        # TODO: đi từ head, gom data vào một list rồi trả về
        pass


# %%
kiem_tra_4_1(DanhSachLienKet)

# %% [markdown]
# ### 🎯 Bài tập 4.2 — Lộ trình waypoint bằng danh sách liên kết
#
# **Đầu vào:** class `DanhSachLienKet` của bài 4.1 (đã chạy). Bộ chấm tự tạo `LoTrinh()` và gọi
# phương thức. Bạn không cần tạo object.
#
# **Bạn viết:** class `LoTrinh` kế thừa `DanhSachLienKet` (một lộ trình **là một** danh sách liên
# kết các waypoint). Không chép lại `them_cuoi`, `duyet`, chỉ thêm:
#
# - `them_dau(data)`: thêm node mới vào **đầu** danh sách.
# - `do_dai()`: trả số node.
# - `__str__()`: `data` của các node theo thứ tự, nối bằng `" -> "`. Danh sách rỗng thì là `""`.
#   Dùng lại `self.duyet()` cho gọn.
#
# **Đầu ra:** giá trị các phương thức trả về và chuỗi của `str(lt)`.
#
# **Ví dụ:**
#
# | Lời gọi | Kết quả |
# |---|---|
# | `lt = LoTrinh()`, `lt.them_cuoi("WP1")`, `lt.them_cuoi("WP2")`, `lt.them_dau("XUAT_PHAT")`, rồi `lt.duyet()` | `["XUAT_PHAT", "WP1", "WP2"]` |
# | `lt.do_dai()` | `3` |
# | `str(lt)` | `"XUAT_PHAT -> WP1 -> WP2"` |
# | `LoTrinh().do_dai()` | `0` |
#
# **Bộ chấm:** 7 kịch bản, gồm kiểm tra `LoTrinh` kế thừa `DanhSachLienKet`, `them_dau` vào lộ trình
# rỗng rồi `them_cuoi`, và `str` của lộ trình rỗng.

# %%
class LoTrinh:   # TODO: sửa dòng này để kế thừa DanhSachLienKet
    def them_dau(self, data):
        # TODO: node mới trỏ tới head cũ, rồi thành head
        pass

    def do_dai(self):
        # TODO
        pass

    def __str__(self):
        # TODO: " -> ".join(...) trên self.duyet()
        pass


# %%
kiem_tra_4_2(LoTrinh)

# %% [markdown]
# ---
# ## Dự án tuần 4 — Máy tính diện tích đa giác
#
# Hình vuông là một hình chữ nhật có hai cạnh bằng nhau. Tính chất này quyết định cách viết
# `HinhVuong`:
#
# - Phương thức nào chỉ dùng `chieu_dai`, `chieu_rong` mà không quan tâm hai cạnh có bằng nhau không
#   (`dien_tich`, `chu_vi`) thì kế thừa nguyên từ `HinhChuNhat`, không cần viết lại.
# - Phương thức nào có thể làm hai cạnh lệch nhau, cụ thể là đổi một cạnh, thì `HinhVuong` phải tự viết
#   để đổi cả hai cạnh cùng lúc.
#
# **Đầu vào:** bộ chấm tự tạo `HinhChuNhat(...)`, `HinhVuong(...)` và gọi phương thức. Bạn không cần tạo
# object.
#
# **Bạn viết:** hai class.
#
# - `HinhChuNhat`:
#   - `__init__(self, chieu_dai, chieu_rong)`: lưu hai thuộc tính cùng tên.
#   - `dien_tich()`: $S = a \times b$, trong đó $a$ là `chieu_dai`, $b$ là `chieu_rong`.
#   - `chu_vi()`: $P = 2(a + b)$.
# - `HinhVuong(HinhChuNhat)`:
#   - `__init__(self, canh)`: gọi `super().__init__(canh, canh)`.
#   - `dat_canh(canh_moi)`: đổi cả `chieu_dai` và `chieu_rong` sang `canh_moi`.
#   - không viết lại `dien_tich`, `chu_vi`.
#
# **Đầu ra:** giá trị các phương thức trả về, và hai thuộc tính sau khi `dat_canh`.
#
# **Ví dụ:**
#
# | Lời gọi | Kết quả |
# |---|---|
# | `hcn = HinhChuNhat(5, 3)` rồi `hcn.dien_tich()`, `hcn.chu_vi()` | `15`, `16` |
# | `hv = HinhVuong(4)` rồi `hv.dien_tich()`, `hv.chu_vi()` | `16`, `16` |
# | `hv.dat_canh(6)` rồi `hv.dien_tich()`, `hv.chieu_dai`, `hv.chieu_rong` | `36`, `6`, `6` |
# | `isinstance(HinhVuong(2), HinhChuNhat)` | `True` |
#
# **Bộ chấm:** 4 kịch bản, đúng như bảng trên.

# %%
class HinhChuNhat:
    def __init__(self, chieu_dai, chieu_rong):
        # TODO: lưu chieu_dai và chieu_rong
        pass

    def dien_tich(self):
        # TODO
        pass

    def chu_vi(self):
        # TODO
        pass


class HinhVuong:   # TODO: sửa dòng này để kế thừa HinhChuNhat
    def __init__(self, canh):
        # TODO: gọi super().__init__(canh, canh)
        pass

    def dat_canh(self, canh_moi):
        # TODO: đổi cả chieu_dai và chieu_rong sang canh_moi
        pass


# %%
kiem_tra_du_an(HinhChuNhat, HinhVuong)

# %% [markdown]
# Vẽ các hình do class của bạn tạo ra.

# %%
from tests.tien_ich_du_lieu import ve_cac_hinh

hinh_vuong = HinhVuong(4)
hinh_vuong_lon = HinhVuong(4)
hinh_vuong_lon.dat_canh(6)
ve_cac_hinh([HinhChuNhat(5, 3), hinh_vuong, hinh_vuong_lon])

# %% [markdown]
# ---
# ## Tổng kết tuần 4
#
# Chạy ô dưới để kiểm tra toàn bộ bài trong tuần.

# %%
ket_qua = [
    kiem_tra_1_1(CamBien, CamBienKhoangCach),
    kiem_tra_1_2(LoiNgoaiTam, doc_khoang_cach),
    kiem_tra_2_1(NguonLidar, NguonObd, NguonGps),
    kiem_tra_2_2(so_mau_theo_nguon),
    kiem_tra_2_3(XeDien),
    kiem_tra_3_1(dao_nguoc_bang_stack),
    kiem_tra_3_2(dieu_huong_waypoint),
    kiem_tra_3_3(LichSuLenh),
    kiem_tra_3_4(canh_bao_tho, canh_bao_loc),
    kiem_tra_4_1(DanhSachLienKet),
    kiem_tra_4_2(LoTrinh),
    kiem_tra_du_an(HinhChuNhat, HinhVuong),
]

print(f"\nTONG KET TUAN 4: {sum(ket_qua)}/{len(ket_qua)} bai dat.")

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
#    trong Drive), chọn repo của bạn, đường dẫn `week4/week_4.ipynb`, ghi commit
#    message dạng `week4: hoan thanh bai tap`.
# 3. Mở tab Actions của repo: dấu xanh là mọi bài đạt, dấu đỏ là còn bài sai.
