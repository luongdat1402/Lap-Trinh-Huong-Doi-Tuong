# Hệ Thống Quản Lý Trung Tâm Tiếng Anh (Python OOP + Flask)

Dự án môn Lập trình Hướng đối tượng (OOP) kết hợp giao diện Web **Flask + HTML/CSS/JS** (bảng màu Sage Green Pastel `#E5E8CE` / `#789575`, typography **Be Vietnam Pro**, thiết kế tương tác Drawer/Modal và reduced-motion theo chuẩn Ruler Design) cùng chế độ **Console CLI**.

## Cấu trúc thư mục

- `patterns/observer.py`: Giao diện `IObserver` và `ISubject` (Observer Pattern).
- `models/`: `Person` (Abstract), `Student`, `Teacher`, `Admin`, `Course`, `ScheduleSlot`.
- `services/`: `ConflictChecker` (kiểm tra trùng lịch), `QuizService` (sinh đề & chấm điểm JSON), `CenterRepository` (nạp/lưu trạng thái CSV & JSON).
- `utils/csv_helper.py`: Đọc/ghi `data/students.csv`.
- `data/`: `students.csv`, `users.json`, `questions.json`, `schedules.json`.
- `app.py`: Web server Flask với phân quyền 3 vai trò (`ADMIN`, `TEACHER`, `STUDENT`).
- `main.py`: Giao diện Console CLI dự phòng.

## Hướng dẫn chạy

Mở PowerShell trong VS Code, sau đó chạy các lệnh sau (đặt đường dẫn trong dấu ngoặc kép vì tên thư mục có khoảng trắng):

```powershell
cd "C:\Users\asus\Documents\Lập Trình Hướng Đối Tượng\english_center_management"
python -m pip install -r requirements.txt
python app.py
```

Giữ cửa sổ terminal mở khi sử dụng ứng dụng, rồi truy cập `http://127.0.0.1:5000` trên trình duyệt. Để tắt web server, nhấn `Ctrl+C` trong terminal.

Trang đăng nhập hỗ trợ nút **Đăng nhập nhanh 1-Click** cho Admin, Giảng viên, Học viên hoặc nhập tài khoản từ `data/users.json` với mật khẩu `123`.

Chế độ Console CLI:

```bash
python main.py
```
https://lap-trinh-huong-doi-tuong.onrender.com/
