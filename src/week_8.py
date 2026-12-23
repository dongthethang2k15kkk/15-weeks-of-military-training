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
# [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/dongthethang2k15kkk/15-weeks-of-military-training/blob/main/week8/week_8.ipynb)
#
# # Tuần 8 — Perception Lab: LiDAR, Camera và giám sát an toàn
#
# Notebook này là phần thực hành (Phần 4) của bài giảng *Hệ thống nhận thức (Perception) trên xe tự hành*. Bạn
# viết ba hàm nối ba phần của bài giảng:
#
# | Hàm | Phần trong bài giảng | Việc của hàm |
# |---|---|---|
# | `step1_lidar_polar_to_cartesian` | Phần 1 — Cảm biến | lọc điểm LiDAR lỗi, đổi toạ độ cực sang toạ độ Đề-các |
# | `step2_project_3d_to_2d` | Phần 2 — Hợp nhất cảm biến | chiếu một điểm 3D lên ảnh Camera bằng ma trận `K` |
# | `step3_runtime_monitor` | Phần 3 — Giám sát vận hành | bật cảnh báo khi LiDAR và Camera mâu thuẫn, hoặc khoảng cách nhảy cóc |
#
# Sau đó bạn chạy cả ba hàm trên 20 khung hình liên tiếp: xe tiến lại gần một thùng hàng rơi giữa đường.
#
# Thời lượng: khoảng 35 phút. Thư viện: `numpy`, `matplotlib` (Colab có sẵn).
#
# **Quy tắc:** không sửa nội dung các ô kiểm tra. Chỉ viết code vào chỗ `# --- VIẾT CODE CỦA BẠN TẠI ĐÂY ---`.

# %%
# Ô thiết lập - chạy đầu tiên, mỗi lần mở notebook.
import os
import sys
import urllib.request

REPO_RAW = "https://raw.githubusercontent.com/dongthethang2k15kkk/15-weeks-of-military-training/main"

# File của tuần này. Trên Colab luôn tải lại file bộ chấm, vì bản cũ của tuần trước có thể còn trong máy ảo.
FILE_TESTS = ("runner.py", "test_week8.py", "kich_ban_perception.py")
FILE_DATA = ()

# Mở notebook từ thư mục week8/ trên máy: lùi ra thư mục gốc, nơi có sẵn tests/.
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

import numpy as np
import matplotlib.pyplot as plt

# Cấu hình hệ thống cảm biến và dữ liệu mô phỏng (không sửa)
from tests.kich_ban_perception import IMG_HEIGHT, IMG_WIDTH, K_MATRIX, generate_simulation_data
from tests.test_week8 import (
    kiem_tra_cau_hoi,
    kiem_tra_lab,
    kiem_tra_todo_1,
    kiem_tra_todo_2,
    kiem_tra_todo_3,
    thu,
)

print("Moi truong san sang. Phien ban Python:", sys.version.split()[0], "| NumPy:", np.__version__)

# %% [markdown]
# ---
# ## Công thức dùng trong bài
#
# **LiDAR đo khoảng cách bằng thời gian bay (Time-of-Flight).** Tia laser đi tới vật rồi dội về, nên
# quãng đường một chiều bằng một nửa:
#
# $$d = \frac{c \cdot \Delta t}{2}$$
#
# với $c \approx 3 \times 10^8$ m/s là vận tốc ánh sáng, $\Delta t$ là thời gian từ lúc phát tới lúc nhận.
#
# **Đổi toạ độ cực sang toạ độ Đề-các.** Mỗi điểm LiDAR là một cặp (góc $\theta$, khoảng cách $r$). Trục
# $x$ hướng thẳng trước mũi xe, trục $y$ hướng sang trái:
#
# $$x = r \cos\theta \qquad y = r \sin\theta$$
#
# Góc trong dữ liệu tính bằng độ, `np.cos` và `np.sin` cần radian.
#
# **Chiếu điểm 3D lên ảnh (mô hình lỗ kim).** Một điểm $(X_C, Y_C, Z_C)$ trong hệ toạ độ Camera, với $Z_C$
# là chiều sâu, rơi vào điểm ảnh $(u, v)$:
#
# $$\begin{bmatrix} u \\ v \\ 1 \end{bmatrix} = \frac{1}{Z_C} \begin{bmatrix} f_x & 0 & c_x \\ 0 & f_y & c_y \\ 0 & 0 & 1 \end{bmatrix} \begin{bmatrix} X_C \\ Y_C \\ Z_C \end{bmatrix}$$
#
# Ma trận ở giữa là $K$: $f_x, f_y$ là tiêu cự tính bằng pixel, $(c_x, c_y)$ là tâm quang học. Trong bài,
# `K_MATRIX` đã cho sẵn với ảnh $640 \times 480$, $f_x = f_y = 500$, $c_x = 320$, $c_y = 240$.
#
# Hệ toạ độ Camera khác hệ toạ độ xe: $X_C$ hướng sang phải, $Y_C$ hướng xuống, $Z_C$ hướng về phía trước.
#
# **Hai quy tắc giám sát (không cần nhãn chuẩn):**
#
# 1. Đối chiếu chéo (Cross-Sensor): LiDAR thấy vật gần hơn 5.0 m, vật nằm trong vùng nhìn của Camera,
#    nhưng Camera không phát hiện được gì.
# 2. Nhất quán theo thời gian (Temporal): khoảng cách vật cản đổi hơn 3.0 m giữa hai khung hình liên tiếp.
#    Ở 10 Hz, hai khung hình cách nhau 0.1 s, đổi 3 m nghĩa là vật lao với 108 km/h.

# %%
print("Khung ảnh:", IMG_WIDTH, "x", IMG_HEIGHT)
print(K_MATRIX)

# %% [markdown]
# ---
# ## Kịch bản 20 khung hình
#
# Hàm `generate_simulation_data()` trả về list 20 khung hình. Xe chạy thẳng, tiến lại gần một thùng hàng rơi
# giữa đường rồi dừng trước nó:
#
# | Frame | Khoảng cách tới thùng hàng | LiDAR | Camera |
# |---|---|---|---|
# | 0 – 7 | 12.0 m giảm dần tới 5.5 m | thấy | thấy |
# | 8 – 12 | 4.9 m giảm dần tới 4.3 m | thấy | **không thấy**: thùng hàng là vật lạ, ngoài các lớp mạng đã học |
# | 13 – 19 | 4.2 m, xe đã dừng | thấy | thấy |
# | 15 | 4.2 m | **nhiễu**: đo ra 18.0 m | thấy |
#
# Mỗi khung hình là một dict:
#
# | Khoá | Nghĩa |
# |---|---|
# | `"frame_id"` | số thứ tự 0–19 |
# | `"angles_deg"` | mảng 181 góc quét từ -90 đến 90 độ, 0 độ là thẳng trước mũi xe, góc dương lệch trái |
# | `"lidar_ranges"` | mảng 181 khoảng cách (m). Đường trống trả về khoảng 25 m. Có lẫn điểm lỗi `0.0`, `0.05`, `nan`, `inf` |
# | `"camera_detections"` | list các vật Camera nhận diện được, mỗi vật là dict `{"label": ..., "confidence": ...}`, rỗng khi Camera không thấy gì |

# %%
# 💻 Ví dụ: xem khung hình 8, lúc Camera bắt đầu không thấy thùng hàng
frames = generate_simulation_data(num_frames=20)
khung_8 = frames[8]

print("frame_id:", khung_8["frame_id"])
print("5 góc đầu      :", khung_8["angles_deg"][:6])
print("5 khoảng cách đầu:", khung_8["lidar_ranges"][:6])
print("góc -6 đến 6   :", khung_8["angles_deg"][84:97])
print("khoảng cách    :", khung_8["lidar_ranges"][84:97])
print("camera_detections:", khung_8["camera_detections"])
print("camera_detections ở frame 7:", frames[7]["camera_detections"])

# %% [markdown]
# Thùng hàng chiếm các góc từ -5 đến 5 độ, nên ở đó khoảng cách đo được là 4.9 m. Ở góc 2 độ có một điểm "ma"
# `0.05`: giọt nước bám trên kính cảm biến. Nếu không lọc, bộ giám sát sẽ tưởng có vật cách xe 5 cm.

# %%
# 💻 Ví dụ: đếm điểm lỗi trong khung hình 8
r = khung_8["lidar_ranges"]
print("NaN      :", np.sum(np.isnan(r)))
print("inf      :", np.sum(np.isinf(r)))
print("<= 0.1 m :", np.sum(r <= 0.1))
print(">= 20 m  :", np.sum(r >= 20.0), "(đường trống, không có vật)")

# %% [markdown]
# #### 📖 Cú pháp NumPy dùng trong bài
#
# | Cú pháp | Nghĩa | Ví dụ |
# |---|---|---|
# | `np.array([...])` | tạo mảng từ list | `np.array([1.0, 2.0])` |
# | `a * 2`, `a + b`, `np.cos(a)` | tính trên từng phần tử của mảng, không cần vòng lặp | `np.array([1, 2]) * 2` → `[2, 4]` |
# | `np.deg2rad(a)` | đổi độ sang radian | `np.deg2rad(180)` → `3.14159...` |
# | `a > 3` | mảng `True`/`False` cùng độ dài | `np.array([1, 5]) > 3` → `[False, True]` |
# | `(a > 1) & (a < 5)` | "và" giữa hai mảng điều kiện, mỗi điều kiện phải có ngoặc | |
# | `~m` | đảo mảng điều kiện `m` | `~np.array([True, False])` → `[False, True]` |
# | `np.isnan(a)`, `np.isinf(a)` | `True` ở chỗ là `nan` hoặc `inf` | `np.isnan([1.0, np.nan])` → `[False, True]` |
# | `a[mat_na]` | giữ các phần tử mà `mat_na` là `True` | `np.array([1, 5])[np.array([False, True])]` → `[5]` |
# | `K @ p` | nhân ma trận với vector | ma trận 3×3 nhân vector 3 số ra vector 3 số |
# | `X, Y, Z = p` | tách mảng 3 phần tử thành ba biến | |
# | `int(round(x))` | làm tròn về số nguyên gần nhất | `int(round(263.8))` → `264` |

# %% [markdown]
# ---
# ## 🎯 TODO 1 — Lọc điểm LiDAR và đổi sang toạ độ Đề-các
#
# Thời lượng: khoảng 10 phút.
#
# **Đầu vào:** `angles_deg` là mảng góc (độ), `ranges` là mảng khoảng cách (m) cùng độ dài. Bộ chấm truyền
# vào, bạn không tự khai báo dữ liệu.
#
# **Bạn viết:** phần thân hàm `step1_lidar_polar_to_cartesian(angles_deg, ranges)`, tính trên cả mảng, không
# dùng vòng lặp `for`.
#
# 1. Bỏ các điểm lỗi: `r <= 0.1`, `r >= 20.0`, `nan`, `inf`. Điểm hợp lệ là điểm có $0.1 < r < 20.0$.
# 2. Đổi góc của các điểm còn lại sang radian, tính $x = r \cos\theta$ và $y = r \sin\theta$.
#
# **Đầu ra:** `x, y`, hai mảng NumPy cùng độ dài, chỉ gồm các điểm hợp lệ, giữ thứ tự ban đầu.
#
# **Ví dụ:**
#
# | `angles_deg` | `ranges` | `x` | `y` |
# |---|---|---|---|
# | `[0, 90]` | `[2.0, 3.0]` | `[2.0, 0.0]` | `[0.0, 3.0]` |
# | `[0, 30, 60, 90, -45]` | `[0.05, 10.0, 25.0, nan, 4.0]` | `[8.6603, 2.8284]` | `[5.0, -2.8284]` |
#
# `x` ở góc 90 độ ra `1.8e-16` thay vì `0.0` là sai số làm tròn của `cos`, bộ chấm làm tròn 4 chữ số nên
# không sao.
#
# **Bộ chấm:** gọi hàm với nhiều mảng, kể cả mảng toàn điểm lỗi (khi đó trả về hai mảng rỗng).

# %%
def step1_lidar_polar_to_cartesian(angles_deg, ranges):
    """
    [TODO 1 - Phần 1: Xử lý dữ liệu LiDAR]
    Chuyển đổi dữ liệu quét LiDAR từ tọa độ cực (r, theta) sang Đề-các (x, y).
    Quy ước hệ trục trên xe:
      - Trục X: Hướng thẳng về phía trước mũi xe (x = r * cos(theta))
      - Trục Y: Hướng sang ngang bên trái xe (y = r * sin(theta))
    Yêu cầu:
      1. Lọc bỏ các điểm lỗi (r <= 0.1 hoặc r >= 20.0 hoặc np.isinf(r) hoặc np.isnan(r)).
      2. Chuyển angles_deg sang radian (dùng np.deg2rad).
      3. Tính mảng tọa độ x, y bằng vectorization của NumPy (không dùng vòng lặp for).
    Trả về:
      x, y (2 mảng NumPy 1 chiều chứa tọa độ các điểm hợp lệ)
    """
    # --- VIẾT CODE CỦA BẠN TẠI ĐÂY ---
    x = np.array([])
    y = np.array([])
    # ---------------------------------
    return x, y


thu(step1_lidar_polar_to_cartesian, np.array([0.0, 90.0]), np.array([2.0, 3.0]))
thu(step1_lidar_polar_to_cartesian, np.array([0.0, 30.0, 60.0, 90.0, -45.0]), np.array([0.05, 10.0, 25.0, np.nan, 4.0]))

# %%
dat_todo_1 = kiem_tra_todo_1(step1_lidar_polar_to_cartesian)

# %% [markdown]
# Làm xong TODO 1, chạy ô dưới để xem khung hình 8 nhìn từ trên xuống (Bird's-Eye View): cụm điểm phía trước là
# thùng hàng, các điểm đường trống 25 m và điểm lỗi đã bị lọc.

# %%
# 💻 Ví dụ: khung hình 8 nhìn từ trên xuống
if dat_todo_1:
    x8, y8 = step1_lidar_polar_to_cartesian(khung_8["angles_deg"], khung_8["lidar_ranges"])
    print(len(x8), "điểm hợp lệ")
    plt.figure(figsize=(5, 5))
    plt.scatter(y8, x8, s=15, label="điểm LiDAR")
    plt.scatter([0], [0], marker="^", s=120, color="black", label="xe")
    plt.gca().invert_xaxis()                  # y dương (bên trái) vẽ bên trái
    plt.xlim(3, -3)
    plt.ylim(-0.5, 6)
    plt.xlabel("y (m), dương là bên trái")
    plt.ylabel("x (m), phía trước")
    plt.title("Frame 8 - điểm LiDAR hợp lệ")
    plt.legend()
    plt.show()
else:
    print("Làm xong TODO 1 rồi chạy lại ô này.")

# %% [markdown]
# ---
# ## 🎯 TODO 2 — Chiếu điểm 3D lên ảnh Camera
#
# Thời lượng: khoảng 10 phút.
#
# **Đầu vào:** `point_3d` là mảng `[X_cam, Y_cam, Z_cam]` trong hệ toạ độ Camera (m), `K` là ma trận nội tham số
# 3×3. Bộ chấm truyền vào. Hai hằng số `IMG_WIDTH = 640`, `IMG_HEIGHT = 480` đã có sẵn từ ô thiết lập.
#
# **Bạn viết:** phần thân hàm `step2_project_3d_to_2d(point_3d, K)`.
#
# 1. Nếu `Z_cam <= 0` (vật nằm sau lưng Camera), trả về `(None, None, False)`.
# 2. Tính `uvw = K @ point_3d`, rồi chia `uvw[0]` và `uvw[1]` cho `Z_cam`, làm tròn về số nguyên gần nhất bằng
#    `int(round(...))` để được `u`, `v`.
# 3. `is_inside_fov` là `True` khi `0 <= u < IMG_WIDTH` và `0 <= v < IMG_HEIGHT`.
#
# **Đầu ra:** tuple `(u, v, is_inside_fov)`. Điểm ra ngoài khung vẫn trả về `u`, `v` đã tính, chỉ có
# `is_inside_fov` là `False`.
#
# **Ví dụ** với `K_MATRIX`:
#
# | `point_3d` | Kết quả | Vì sao |
# |---|---|---|
# | `[0.0, 0.0, 5.0]` | `(320, 240, True)` | điểm trên trục quang học rơi vào tâm ảnh |
# | `[1.0, 0.5, 2.0]` | `(570, 365, True)` | $u = (500 \cdot 1 + 320 \cdot 2) / 2$ |
# | `[0.5, 0.0, -3.0]` | `(None, None, False)` | $Z_C < 0$ |
# | `[2.0, 0.0, 2.0]` | `(820, 240, False)` | $u = 820$, ra ngoài khung 640 |
#
# **Bộ chấm:** gọi hàm với nhiều điểm, kể cả điểm nằm đúng mép ảnh.

# %%
def step2_project_3d_to_2d(point_3d, K):
    """
    [TODO 2 - Phần 2: Hợp nhất cảm biến - Chiếu tọa độ 3D lên ảnh 2D]
    Chiếu một điểm vật cản 3D trong hệ tọa độ Camera [X_cam, Y_cam, Z_cam]
    lên mặt phẳng ảnh 2D (u, v) theo công thức:
        [u, v, 1]^T = (1 / Z_cam) * K @ [X_cam, Y_cam, Z_cam]^T
    Yêu cầu:
      1. Nếu Z_cam <= 0 (vật nằm sau lưng camera), trả về (None, None, False).
      2. Nhân ma trận K với vector point_3d (dùng toán tử @ hoặc np.dot), sau đó chia cho Z_cam.
      3. Lấy tọa độ nguyên (u, v) và kiểm tra xem điểm ảnh có nằm trong khung hình
         (0 <= u < IMG_WIDTH và 0 <= v < IMG_HEIGHT) hay không.
    Trả về:
      (u, v, is_inside_fov) -> (int, int, bool)
    """
    # --- VIẾT CODE CỦA BẠN TẠI ĐÂY ---
    u, v, is_inside_fov = 0, 0, False
    # ---------------------------------
    return u, v, is_inside_fov


thu(step2_project_3d_to_2d, np.array([0.0, 0.0, 5.0]), K_MATRIX)
thu(step2_project_3d_to_2d, np.array([1.0, 0.5, 2.0]), K_MATRIX)
thu(step2_project_3d_to_2d, np.array([0.5, 0.0, -3.0]), K_MATRIX)
thu(step2_project_3d_to_2d, np.array([2.0, 0.0, 2.0]), K_MATRIX)

# %%
dat_todo_2 = kiem_tra_todo_2(step2_project_3d_to_2d)

# %% [markdown]
# ---
# ## 🎯 TODO 3 — Bộ giám sát an toàn khi chạy (Run-time Monitor)
#
# Thời lượng: khoảng 10 phút.
#
# **Đầu vào:** bốn tham số do bộ chấm (và vòng lặp 20 khung hình ở phần sau) truyền vào:
#
# | Tham số | Nghĩa |
# |---|---|
# | `min_lidar_dist` | khoảng cách (m) tới điểm LiDAR gần nhất |
# | `prev_lidar_dist` | khoảng cách đáng tin ở khung hình trước, `None` nếu chưa có |
# | `camera_detections` | list các vật Camera nhận diện được, rỗng nếu không thấy gì |
# | `is_in_cam_fov` | `True` nếu vật nằm trong vùng nhìn của Camera |
#
# **Bạn viết:** phần thân hàm `step3_runtime_monitor(min_lidar_dist, prev_lidar_dist, camera_detections, is_in_cam_fov)`,
# kiểm tra hai quy tắc:
#
# 1. Đối chiếu chéo: `min_lidar_dist < 5.0`, `is_in_cam_fov` là `True` và `len(camera_detections) == 0`.
# 2. Nhất quán theo thời gian: `prev_lidar_dist is not None` và `abs(min_lidar_dist - prev_lidar_dist) > 3.0`.
#
# **Đầu ra:** tuple `(status, reason)`. Vi phạm một trong hai quy tắc thì `status` là `"FALLBACK_TRIGGERED"`,
# `reason` là câu ngắn bạn tự viết nói quy tắc nào bị vi phạm. Không vi phạm thì trả về
# `("SAFE", "Normal operation")`.
#
# **Ví dụ** (`hop` là một vật Camera nhận diện được, `{"label": "unknown_box", "confidence": 0.85}`):
#
# | Lời gọi | `status` đúng | Vì sao |
# |---|---|---|
# | `step3_runtime_monitor(4.5, 4.7, [], True)` | `"FALLBACK_TRIGGERED"` | quy tắc 1 |
# | `step3_runtime_monitor(4.5, 4.7, [hop], True)` | `"SAFE"` | Camera có thấy |
# | `step3_runtime_monitor(18.0, 4.2, [hop], True)` | `"FALLBACK_TRIGGERED"` | quy tắc 2, đổi 13.8 m |
# | `step3_runtime_monitor(6.0, None, [hop], True)` | `"SAFE"` | khung hình đầu, chưa có khoảng cách trước |
#
# **Bộ chấm:** gọi hàm với nhiều bộ tham số, kể cả đúng 5.0 m và đúng 3.0 m (hai giá trị này chưa vi phạm).

# %%
def step3_runtime_monitor(min_lidar_dist, prev_lidar_dist, camera_detections, is_in_cam_fov):
    """
    [TODO 3 - Phần 3: Giám sát vận hành (Run-time Monitoring - IEEE Access 2021)]
    Kiểm tra độ tin cậy của khối Perception ở khung hình hiện tại mà không cần nhãn chuẩn.
    Các quy tắc phát hiện lỗi (Anomalies):
      1. Lỗi điểm mù OOD / Mâu thuẫn cảm biến (Cross-Sensor Inconsistency):
         Nếu LiDAR thấy vật cản gần (min_lidar_dist < 5.0m) VÀ vật đó nằm trong vùng
         nhìn của Camera (is_in_cam_fov == True), NHƯNG Camera không phát hiện được
         vật nào (len(camera_detections) == 0).
      2. Lỗi mất nhất quán thời gian (Temporal Inconsistency):
         Nếu ở khung hình trước đã có vật cản (prev_lidar_dist is not None), và khoảng cách
         giữa 2 khung hình liên tiếp thay đổi đột ngột quá 3.0m (abs(min_lidar_dist - prev_lidar_dist) > 3.0).
    Trả về:
      (status, reason)
      - status: "SAFE" nếu bình thường, "FALLBACK_TRIGGERED" nếu phát hiện 1 trong 2 lỗi trên.
      - reason: Chuỗi mô tả lý do cảnh báo (ví dụ: "OOD Blind Spot: LiDAR saw object but Camera missed").
    """
    # --- VIẾT CODE CỦA BẠN TẠI ĐÂY ---
    status = "SAFE"
    reason = "Normal operation"
    # ---------------------------------
    return status, reason


hop = {"label": "unknown_box", "confidence": 0.85}
thu(step3_runtime_monitor, 4.5, 4.7, [], True)
thu(step3_runtime_monitor, 4.5, 4.7, [hop], True)
thu(step3_runtime_monitor, 18.0, 4.2, [hop], True)
thu(step3_runtime_monitor, 6.0, None, [hop], True)

# %%
dat_todo_3 = kiem_tra_todo_3(step3_runtime_monitor)

# %% [markdown]
# ---
# ## Chạy cả chuỗi 20 khung hình
#
# Ô dưới đã viết sẵn, bạn đọc để biết ba hàm của mình được nối với nhau thế nào. Ở mỗi khung hình:
#
# 1. `step1` lọc điểm LiDAR, lấy điểm gần xe nhất: khoảng cách `min_dist` và toạ độ `(nearest_x, nearest_y)`.
# 2. Đổi điểm đó từ hệ toạ độ xe (X tiến, Y trái) sang hệ Camera (X_cam phải, Y_cam xuống, Z_cam tiến), với
#    Camera đặt cao hơn tâm thùng hàng 0.2 m, rồi `step2` chiếu lên ảnh để biết vật có trong vùng nhìn không.
# 3. `step3` quyết định `SAFE` hay `FALLBACK_TRIGGERED`.
#
# Khoảng cách làm mốc `prev_dist` chỉ cập nhật ở khung hình `SAFE`. Khung hình 15 bị đánh dấu nhiễu nên con số
# 18.0 m không được dùng làm mốc cho khung hình 16.

# %%
history_dist = []
history_status = []

if dat_todo_1 and dat_todo_2 and dat_todo_3:
    prev_dist = None
    print(f"{'Frame':<6} | {'LiDAR Min(m)':<13} | {'Cam Pixel (u,v)':<16} | {'Trạng thái Monitor'}")
    print("-" * 75)

    for data in generate_simulation_data(num_frames=20):
        fid = data["frame_id"]

        # Bước 1: chuyển toạ độ LiDAR, tìm điểm gần nhất
        x_pts, y_pts = step1_lidar_polar_to_cartesian(data["angles_deg"], data["lidar_ranges"])
        distances = np.sqrt(x_pts**2 + y_pts**2)
        min_idx = np.argmin(distances)
        min_dist = float(distances[min_idx])
        nearest_x, nearest_y = x_pts[min_idx], y_pts[min_idx]

        # Bước 2: đổi sang hệ Camera và chiếu lên ảnh
        point_in_cam = np.array([-nearest_y, 0.2, nearest_x])
        u, v, in_fov = step2_project_3d_to_2d(point_in_cam, K_MATRIX)

        # Bước 3: giám sát vận hành
        status, reason = step3_runtime_monitor(min_dist, prev_dist, data["camera_detections"], in_fov)

        history_dist.append(min_dist)
        history_status.append(status)
        if status == "SAFE":
            prev_dist = min_dist

        cam_str = f"({u}, {v})" if in_fov else "Out of FOV"
        alert_str = f"{status} -> {reason}" if status != "SAFE" else status
        print(f"{fid:<6} | {min_dist:<13.2f} | {cam_str:<16} | {alert_str}")
else:
    print("Làm cho ba ô kiểm tra TODO 1, 2, 3 đều đạt rồi chạy lại ô này.")

# %%
# 💻 Biểu đồ: khoảng cách LiDAR theo khung hình, khung hình bật cảnh báo tô đỏ
if history_status:
    plt.figure(figsize=(10, 4))
    frames_idx = range(len(history_dist))
    plt.plot(frames_idx, history_dist, "b-o", label="Khoảng cách vật cản (LiDAR)")
    da_ghi_nhan = False
    for i, st in enumerate(history_status):
        if st == "FALLBACK_TRIGGERED":
            plt.plot(i, history_dist[i], "ro", markersize=10, label="" if da_ghi_nhan else "Fallback Triggered")
            da_ghi_nhan = True
    plt.axhline(5.0, color="orange", linestyle="--", label="Ngưỡng cảnh báo gần (5m)")
    plt.xticks(list(frames_idx))
    plt.xlabel("Frame ID (Thời gian)")
    plt.ylabel("Khoảng cách (m)")
    plt.title("Kết quả Run-Time Monitoring trên chuỗi 20 khung hình")
    plt.grid(True, linestyle=":", alpha=0.6)
    plt.legend()
    plt.tight_layout()
    plt.show()

# %%
kiem_tra_lab(history_status)

# %% [markdown]
# ---
# ## Câu hỏi phản biện
#
# Thời lượng: khoảng 5 phút. Mỗi câu chọn một đáp án ở ô chọn bên phải dòng `cau_hoi_...` (trên Colab), hoặc
# sửa thẳng chuỗi trong dấu nháy thành `"A"`, `"B"`, `"C"` hay `"D"`.
#
# **Câu 1.** Mạng phân đoạn ngữ nghĩa học 19 lớp (đường, xe, người, cây, biển báo...). Tại sao chỉ nhìn xác
# suất Softmax cao nhất thì không phát hiện được thùng hàng lạ rơi trên đường?
#
# | | |
# |---|---|
# | A | Vì mạng chạy quá chậm, không kịp xử lý trong 33 ms |
# | B | Vì Softmax ép tổng xác suất 19 lớp bằng 1, thùng hàng bị gán vào lớp gần nhất là mặt đường với độ tự tin rất cao |
# | C | Vì Camera không chụp được thùng hàng |
# | D | Vì Softmax chỉ dùng được cho dữ liệu LiDAR |
#
# **Câu 2.** Trời mưa phùn ban đêm: Camera bị lóa đèn xe đi ngược chiều, LiDAR nhiễu hạt mưa ở cự ly gần. Cảm
# biến nào là chỗ dựa chính cho bộ giám sát?
#
# | | |
# |---|---|
# | A | Camera |
# | B | LiDAR |
# | C | Radar sóng milimet |
# | D | IMU |

# %%
cau_hoi_1 = "chua chon"  # @param ["chua chon", "A", "B", "C", "D"]
cau_hoi_2 = "chua chon"  # @param ["chua chon", "A", "B", "C", "D"]

# %%
kiem_tra_cau_hoi(cau_hoi_1, cau_hoi_2)

# %% [markdown]
# ---
# ## Tổng kết tuần 8
#
# Chạy ô dưới để kiểm tra toàn bộ bài trong tuần.

# %%
ket_qua = [
    kiem_tra_todo_1(step1_lidar_polar_to_cartesian),
    kiem_tra_todo_2(step2_project_3d_to_2d),
    kiem_tra_todo_3(step3_runtime_monitor),
    kiem_tra_lab(history_status),
    kiem_tra_cau_hoi(cau_hoi_1, cau_hoi_2),
]

print(f"\nTONG KET TUAN 8: {sum(ket_qua)}/{len(ket_qua)} bai dat.")

# %% [markdown]
# ### Lưu bài và nộp bài
#
# Bản mở từ link là bản của repo, không lưu được bài làm. Vào `File > Save a copy in Drive` ngay từ đầu rồi làm
# trên bản trong Drive.
#
# Để nộp bài:
#
# 1. Dùng repo bạn đã tạo từ template (chưa có thì tạo tại
#    https://github.com/dongthethang2k15kkk/15-weeks-of-military-training/generate, nên chọn Private).
# 2. Ở bản trong Drive, vào `File > Save a copy in GitHub`, chọn repo của bạn, đường dẫn `week8/week_8.ipynb`,
#    ghi commit message dạng `week8: hoan thanh bai tap`.
# 3. Mở tab Actions của repo: dấu xanh là mọi bài đạt, dấu đỏ là còn bài sai.
