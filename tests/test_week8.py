"""Bộ test tuần 8 - Perception Lab: LiDAR, phép chiếu Camera và giám sát an toàn.

  - TODO 1, 2, 3: kiem_tra_todo_* nhận HÀM, tự gọi với nhiều đầu vào. Kết quả mảng NumPy được đổi sang list
    làm tròn 4 chữ số để so.
  - kiem_tra_lab: nhận list trạng thái của 20 khung hình.
  - Hai câu hỏi phản biện: chấm bằng cham_an_dap_an (không in đáp án).
"""

from __future__ import annotations

try:
    from .runner import Case, cham_an_dap_an, kiem_tra, kiem_tra_gia_tri, thu  # noqa: F401 - thu cho notebook import
except ImportError:  # khi chạy trực tiếp trong Colab, không qua package
    from runner import Case, cham_an_dap_an, kiem_tra, kiem_tra_gia_tri, thu  # noqa: F401

import numpy as np

NAN = float("nan")
INF = float("inf")

K_CHAM = np.array([[500.0, 0.0, 320.0], [0.0, 500.0, 240.0], [0.0, 0.0, 1.0]])
HOP = {"label": "unknown_box", "confidence": 0.85}


def _lam_tron(gia_tri):
    """Mảng, list, tuple, số NumPy -> list/tuple số thực Python làm tròn 4 chữ số, để so và in dễ đọc."""
    if gia_tri is None:
        return None
    if isinstance(gia_tri, np.ndarray):
        gia_tri = gia_tri.tolist()
    if isinstance(gia_tri, (list, tuple)):
        ra = [_lam_tron(x) for x in gia_tri]
        return tuple(ra) if isinstance(gia_tri, tuple) else ra
    if isinstance(gia_tri, (int, float, np.integer, np.floating)) and not isinstance(gia_tri, bool):
        return round(float(gia_tri), 4) + 0.0   # + 0.0 đổi -0.0 thành 0.0
    return gia_tri


# --------------------------------------------------------------------------
# TODO 1 - step1_lidar_polar_to_cartesian(angles_deg, ranges) -> (x, y)
# --------------------------------------------------------------------------

def _goi_todo_1(ham):
    def goi(angles_deg, ranges):
        ket_qua = ham(np.array(angles_deg, dtype=float), np.array(ranges, dtype=float))
        if not (isinstance(ket_qua, tuple) and len(ket_qua) == 2):
            return f"cần trả về tuple (x, y), hàm lại trả về {type(ket_qua).__name__}"
        return (_lam_tron(list(ket_qua[0])), _lam_tron(list(ket_qua[1])))
    goi.__name__ = "step1_lidar_polar_to_cartesian"
    return goi


def kiem_tra_todo_1(step1_lidar_polar_to_cartesian):
    ham = step1_lidar_polar_to_cartesian
    return kiem_tra(
        "TODO 1 - Đổi điểm LiDAR từ toạ độ cực sang Đề-các",
        _goi_todo_1(ham) if callable(ham) else None,
        [
            Case(args=([0, 90], [2.0, 3.0]), expected=([2.0, 0.0], [0.0, 3.0]),
                 mo_ta="0 độ là thẳng trước mũi xe, 90 độ là bên trái"),
            Case(args=([30, -45], [10.0, 4.0]), expected=([8.6603, 2.8284], [5.0, -2.8284]),
                 mo_ta="góc lẻ, góc âm lệch phải"),
            Case(args=([0, 30, 60, 90, -45], [0.05, 10.0, 25.0, NAN, 4.0]),
                 expected=([8.6603, 2.8284], [5.0, -2.8284]), mo_ta="bỏ điểm 0.05, 25.0 và NaN"),
            Case(args=([0, 10, 20, 30], [0.1, 20.0, 19.99, INF]), expected=([18.7845], [6.837]),
                 mo_ta="đúng 0.1 và đúng 20.0 cũng bị bỏ, inf bị bỏ"),
            Case(args=([0, 45], [NAN, 0.0]), expected=([], []), mo_ta="mọi điểm đều lỗi thì trả về hai mảng rỗng"),
        ],
    )


# --------------------------------------------------------------------------
# TODO 2 - step2_project_3d_to_2d(point_3d, K) -> (u, v, is_inside_fov)
# --------------------------------------------------------------------------

def _goi_todo_2(ham):
    def goi(point_3d, K):
        ket_qua = ham(np.array(point_3d, dtype=float), K)
        if not (isinstance(ket_qua, (tuple, list)) and len(ket_qua) == 3):
            return f"cần trả về tuple (u, v, is_inside_fov), hàm lại trả về {ket_qua!r}"
        u, v, trong_khung = ket_qua
        return (_lam_tron(u), _lam_tron(v), bool(trong_khung))
    goi.__name__ = "step2_project_3d_to_2d"
    return goi


def kiem_tra_todo_2(step2_project_3d_to_2d):
    ham = step2_project_3d_to_2d
    return kiem_tra(
        "TODO 2 - Chiếu điểm 3D lên ảnh Camera",
        _goi_todo_2(ham) if callable(ham) else None,
        [
            Case(args=([0.0, 0.0, 5.0], K_CHAM), expected=(320, 240, True), mo_ta="điểm ngay trên trục quang học"),
            Case(args=([1.0, 0.5, 2.0], K_CHAM), expected=(570, 365, True), mo_ta="lệch phải và xuống dưới"),
            Case(args=([0.0, 0.2, 4.2], K_CHAM), expected=(320, 264, True), mo_ta="v = 263.8, làm tròn thành 264"),
            Case(args=([0.5, 0.0, 0.0], K_CHAM), expected=(None, None, False), mo_ta="Z_cam = 0: không chiếu được"),
            Case(args=([0.5, 0.0, -3.0], K_CHAM), expected=(None, None, False), mo_ta="Z_cam < 0: vật sau lưng Camera"),
            Case(args=([2.0, 0.0, 2.0], K_CHAM), expected=(820, 240, False), mo_ta="u = 820, ra ngoài khung 640"),
            Case(args=([0.0, 24.0, 50.0], K_CHAM), expected=(320, 480, False), mo_ta="v = 480, đúng mép dưới là đã ra ngoài"),
            Case(args=([-16.0, -12.0, 25.0], K_CHAM), expected=(0, 0, True), mo_ta="u = 0, v = 0 vẫn nằm trong ảnh"),
        ],
    )


# --------------------------------------------------------------------------
# TODO 3 - step3_runtime_monitor(min_lidar_dist, prev_lidar_dist, camera_detections, is_in_cam_fov)
# --------------------------------------------------------------------------

def _goi_todo_3(ham):
    def goi(min_lidar_dist, prev_lidar_dist, camera_detections, is_in_cam_fov):
        ket_qua = ham(min_lidar_dist, prev_lidar_dist, camera_detections, is_in_cam_fov)
        if not (isinstance(ket_qua, tuple) and len(ket_qua) == 2):
            return f"cần trả về tuple (status, reason), hàm lại trả về {ket_qua!r}"
        status, reason = ket_qua
        if status == "SAFE":
            return ("SAFE", reason)
        if status == "FALLBACK_TRIGGERED":
            return ("FALLBACK_TRIGGERED", "có lý do" if isinstance(reason, str) and reason.strip() else reason)
        return ket_qua
    goi.__name__ = "step3_runtime_monitor"
    return goi


def kiem_tra_todo_3(step3_runtime_monitor):
    ham = step3_runtime_monitor
    an_toan = ("SAFE", "Normal operation")
    bao_dong = ("FALLBACK_TRIGGERED", "có lý do")
    return kiem_tra(
        "TODO 3 - Bộ giám sát an toàn khi chạy",
        _goi_todo_3(ham) if callable(ham) else None,
        [
            Case(args=(4.5, 4.7, [], True), expected=bao_dong, mo_ta="quy tắc 1: vật 4.5 m, Camera không thấy gì"),
            Case(args=(4.5, 4.7, [HOP], True), expected=an_toan, mo_ta="vật 4.5 m nhưng Camera có thấy"),
            Case(args=(4.5, 4.7, [], False), expected=an_toan, mo_ta="vật nằm ngoài vùng nhìn của Camera"),
            Case(args=(5.0, 5.2, [], True), expected=an_toan, mo_ta="đúng 5.0 m chưa tính là gần"),
            Case(args=(18.0, 4.2, [HOP], True), expected=bao_dong, mo_ta="quy tắc 2: nhảy từ 4.2 m lên 18.0 m"),
            Case(args=(1.0, 4.5, [HOP], True), expected=bao_dong, mo_ta="quy tắc 2: tụt từ 4.5 m xuống 1.0 m"),
            Case(args=(7.0, 10.0, [HOP], True), expected=an_toan, mo_ta="đổi đúng 3.0 m chưa tính là đột ngột"),
            Case(args=(6.0, None, [HOP], True), expected=an_toan, mo_ta="khung hình đầu tiên, chưa có khoảng cách trước"),
        ],
    )


# --------------------------------------------------------------------------
# Chạy cả chuỗi 20 khung hình
# --------------------------------------------------------------------------

_DUNG_LAB = ["SAFE"] * 8 + ["FALLBACK_TRIGGERED"] * 5 + ["SAFE"] * 2 + ["FALLBACK_TRIGGERED"] + ["SAFE"] * 4


def kiem_tra_lab(cac_trang_thai):
    """cac_trang_thai: list 20 chuỗi "SAFE" / "FALLBACK_TRIGGERED", theo thứ tự frame 0-19."""
    cac_trang_thai = list(cac_trang_thai) if isinstance(cac_trang_thai, (list, tuple)) else []
    cap = []
    for frame, dung in enumerate(_DUNG_LAB):
        thuc_te = cac_trang_thai[frame] if frame < len(cac_trang_thai) else None
        cap.append((f"frame {frame:2}", thuc_te, dung))
    return kiem_tra_gia_tri("Perception Lab - trạng thái 20 khung hình", cap)


# --------------------------------------------------------------------------
# Hai câu hỏi phản biện
# --------------------------------------------------------------------------

def kiem_tra_cau_hoi(cau_hoi_1, cau_hoi_2):
    return cham_an_dap_an(
        "Câu hỏi phản biện",
        [
            ("câu 1 - vì sao xác suất Softmax cao nhất không bắt được vật lạ", cau_hoi_1, "B",
             "Softmax có buộc mạng chọn một trong 19 lớp không? Thùng hàng xám trên đường nhựa giống lớp nào nhất?"),
            ("câu 2 - cảm biến cứu cánh khi mưa phùn ban đêm", cau_hoi_2, "C",
             "Xem lại hàng 'Hoạt động mưa lớn / Sương mù' trong bảng so sánh bốn nhóm cảm biến."),
        ],
        giai_thich="Softmax ép tổng xác suất 19 lớp bằng 1, nên vật lạ vẫn bị gán vào lớp gần nhất là mặt đường "
                   "với độ tự tin rất cao. Radar dùng sóng milimet xuyên qua mưa, sương và đo vận tốc ngay qua "
                   "hiệu ứng Doppler, nên vẫn đáng tin khi Camera bị lóa và LiDAR nhiễu hạt mưa.",
    )

