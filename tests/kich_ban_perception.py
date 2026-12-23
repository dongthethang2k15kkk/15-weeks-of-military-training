"""Cấu hình cảm biến và dữ liệu mô phỏng 20 khung hình cho Perception Lab (tuần 8).

Giữ cấu trúc của file perception_lab_student.py trong bài giảng (tên hằng số, tên hàm, các khoá của mỗi khung hình),
chỉ chỉnh số liệu để kết quả đúng như slide tổng kết:

  - Frame 0-7  : thùng hàng ở xa (12.0 m giảm dần tới 5.5 m), LiDAR và Camera đều thấy.
  - Frame 8-12 : thùng hàng vào vùng nguy hiểm (4.9 m tới 4.3 m), LiDAR quét rõ nhưng Camera không phát hiện
                 (vật thể lạ, ngoài các lớp mạng đã học).
  - Frame 13-19: xe đã dừng, cách thùng hàng 4.2 m, Camera nhận ra lại.
  - Frame 15   : LiDAR nhiễu đột biến, khoảng cách nhảy từ 4.2 m lên 18.0 m.

Nhiễu sinh bằng hạt giống cố định, lần nào chạy cũng ra đúng các con số như nhau.
"""

from __future__ import annotations

import numpy as np

IMG_WIDTH = 640
IMG_HEIGHT = 480

# Ma trận nội tham số Camera (Intrinsic Matrix K)
# fx = 500, fy = 500 (tiêu cự); cx = 320, cy = 240 (tâm quang học)
K_MATRIX = np.array([
    [500.0, 0.0, 320.0],
    [0.0, 500.0, 240.0],
    [0.0, 0.0, 1.0],
])

KHOANG_CACH_THAT = [12.0, 11.0, 10.0, 9.0, 8.0, 7.0, 6.2, 5.5,
                    4.9, 4.7, 4.5, 4.4, 4.3,
                    4.2, 4.2, 4.2, 4.2, 4.2, 4.2, 4.2]
FRAME_CAMERA_MU = range(8, 13)
FRAME_LIDAR_NHIEU = 15
KHOANG_CACH_NHIEU = 18.0


def generate_simulation_data(num_frames=20):
    """Trả về list khung hình, mỗi khung hình là một dict:

      "frame_id"          : số thứ tự 0-19
      "angles_deg"        : mảng 181 góc quét từ -90 đến 90 độ (0 độ là thẳng trước mũi xe, góc dương lệch trái)
      "lidar_ranges"      : mảng 181 khoảng cách (m). Đường trống trả về khoảng 25 m. Có lẫn điểm lỗi 0.0, 0.05,
                            nan, inf như cảm biến thật
      "camera_detections" : list các vật Camera nhận diện được, mỗi vật là dict {"label", "confidence"};
                            list rỗng khi Camera không thấy gì
    """
    rng = np.random.default_rng(2026)
    frames_data = []
    angles_deg = np.arange(-90, 91, 1)

    for t in range(num_frames):
        # 1. Dữ liệu LiDAR 2D: mặc định đường trống 25 m, cộng nhiễu đo lường tự nhiên.
        ranges = np.full(angles_deg.shape, 25.0)
        ranges += rng.normal(0, 0.05, size=ranges.shape)

        # Vật cản chiếm góc từ -5 đến +5 độ phía trước xe.
        true_distance = KHOANG_CACH_NHIEU if t == FRAME_LIDAR_NHIEU else KHOANG_CACH_THAT[t]
        obj_mask = (angles_deg >= -5) & (angles_deg <= 5)
        ranges[obj_mask] = true_distance

        # Vài tia lỗi như cảm biến thật.
        ranges[3] = np.nan
        ranges[5] = 0.0
        ranges[92] = 0.05      # góc 2 độ: giọt nước bám trên kính, đo ra 5 cm
        ranges[170] = np.inf

        # 2. Kết quả nhận diện của Camera: mù trong frame 8-12.
        camera_detections = []
        if t not in FRAME_CAMERA_MU:
            camera_detections.append({"label": "unknown_box", "confidence": 0.85})

        frames_data.append({
            "frame_id": t,
            "angles_deg": angles_deg,
            "lidar_ranges": ranges,
            "camera_detections": camera_detections,
        })

    return frames_data
