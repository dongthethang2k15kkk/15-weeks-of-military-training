# 15 tuần khổ luyện — AI for Automobile (BK-AUTO)

Khoá Python và AI for Automobile

| Tuần | Chủ đề | Mở trên Colab |
|---|---|---|
| 1 | Nền tảng, cú pháp cơ bản, vòng lặp và đọc file log cảm biến | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/dongthethang2k15kkk/15-weeks-of-military-training/blob/main/week1/week_1.ipynb) |
| 2 | List, tuple, tham số mặc định, chuỗi, dict và set, phân tích dữ liệu cả chuyến xe | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/dongthethang2k15kkk/15-weeks-of-military-training/blob/main/week2/week_2.ipynb) |
| 3 | Xử lý lỗi, ghi file, lập trình hướng đối tượng (class, object), Budget App | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/dongthethang2k15kkk/15-weeks-of-military-training/blob/main/week3/week_3.ipynb) |
| 4 | Kế thừa, đa hình, Stack và Queue, danh sách liên kết, máy tính diện tích đa giác | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/dongthethang2k15kkk/15-weeks-of-military-training/blob/main/week4/week_4.ipynb) |
| 5 | Đọc code, vết chạy và sửa lỗi: Big O, đệ quy, Merge Sort, tìm kiếm nhị phân, bảng băm | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/dongthethang2k15kkk/15-weeks-of-military-training/blob/main/week5/week_5.ipynb) |
| 6 | Đọc code, vết chạy và sửa lỗi: cây BST, đồ thị DFS, memoization, mạng ECU | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/dongthethang2k15kkk/15-weeks-of-military-training/blob/main/week6/week_6.ipynb) |
| 7 | Bài kiểm tra phần Python: 15 câu trong 60 phút, đọc code, sửa lỗi và viết hàm | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/dongthethang2k15kkk/15-weeks-of-military-training/blob/main/week7/week_7.ipynb) |
| 8 | Perception Lab: lọc điểm LiDAR, chiếu điểm 3D lên ảnh Camera, giám sát an toàn trên 20 khung hình | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/dongthethang2k15kkk/15-weeks-of-military-training/blob/main/week8/week_8.ipynb) |

Các tuần sau được thêm vào bảng khi đến tuần đó.

## Cách học

1. Bấm nút "Open in Colab" của tuần hiện tại (cần đăng nhập Google).
2. Vào `File > Save a copy in Drive` ngay từ đầu, rồi làm bài trên bản trong Drive của bạn. Bản mở từ link là bản của repo, không lưu được bài làm.
3. Chạy ô đầu tiên. Ô này tự tải các file của tuần đó về máy ảo Colab, không cần cài gì thêm.
4. Đọc bảng cú pháp, chạy các ô ví dụ, rồi làm bài tập. Mỗi bài tập có một ô kiểm tra ngay bên dưới.

Mỗi tuần chỉ cần mở một notebook. Học tuần mới không phải tải lại file của tuần cũ.

## Nộp bài

1. Tạo repo của bạn từ template, chỉ làm một lần: bấm [Use this template](https://github.com/dongthethang2k15kkk/15-weeks-of-military-training/generate), đặt tên repo, chọn **Private**.
2. Làm bài trên bản trong Drive của bạn. Khi xong, vào `File > Save a copy in GitHub` (dòng này chỉ có trên bản trong Drive, không có trên bản mở thẳng từ link), chọn repo của bạn, đường dẫn đúng thư mục của tuần (ví dụ `week1/week_1.ipynb`), ghi commit message dạng `week1: hoan thanh bai tap`. Lần lưu đầu Colab hỏi quyền truy cập GitHub, chọn cho phép.
3. Mở tab **Actions** của repo. GitHub chạy lại notebook của bạn và chấm: dấu xanh là mọi bài đạt, dấu đỏ là còn bài sai, bấm vào để xem bài nào.

## Dữ liệu

Thư mục [data/](data/) là dữ liệu **mô phỏng** của một chuyến xe dài 180 giây, gồm bốn loại cảm biến: LiDAR đo khoảng cách phía trước, GPS (NMEA), OBD-II và IMU. Mô tả từng cột nằm trong [data/README.md](data/README.md).