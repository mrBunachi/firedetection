# FireDetection_Project

## Tổng quan

Dự án này là một hệ thống phát hiện cháy (Fire Detection). 

Sử dụng mô hình YOLOv8n, phù hợp chạy trên cả máy tính cá nhân mà không cần GPU.

## Yêu cầu

- Python 3.8 hoặc mới hơn
- `requirements.txt` có trong gốc dự án
- (Tùy chọn) model weights: `models/best.pt`

## Thiết lập môi trường ảo (Windows)

1. Tạo virtual environment (tạo trong thư mục gốc của dự án):

```powershell
python -m venv .venv
```

2. Kích hoạt venv

- PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

- CMD:

```cmd
.\.venv\Scripts\activate
```

3. Nâng cấp pip (khuyến nghị):

```powershell
python -m pip install --upgrade pip
```

## Cài đặt thư viện

1. Cài tất cả dependencies từ `requirements.txt`:

```powershell
pip install -r requirements.txt
```

2. Ghi chú: nếu dự án sử dụng PyTorch/torchvision và cần phiên bản tương thích với GPU/CPU, tham khảo trang cài đặt chính thức của PyTorch và cài phiên bản phù hợp trước khi cài `requirements.txt` (nếu cần). Việc cài trực tiếp `pip install -r requirements.txt` thường hoạt động cho môi trường CPU.

## Visualize (Streamlit)

Sau khi đã kích hoạt venv và cài xong dependencies, chạy:

```powershell
streamlit run src/ui.py
```

Hoặc (nếu muốn chạy qua module):

```powershell
python -m streamlit run src/ui.py
```

Mở trình duyệt đến địa chỉ hiển thị (mặc định http://localhost:8501).

Để dừng server Streamlit, nhấn `Ctrl+C` trong terminal đang chạy lệnh.

## Vị trí model

Nếu giao diện cần model đã huấn luyện, hãy đảm bảo file model (ví dụ `models/best.pt`) nằm ở:

```
models/best.pt
```

Hoặc cập nhật đường dẫn tương ứng trong mã (ví dụ `src/detector.py` hoặc `src/ui.py`).

## Vấn đề thường gặp

- Nếu PowerShell báo lỗi khi kích hoạt script: bạn có thể cần thay đổi Execution Policy (chỉ cho tài khoản hiện tại):

```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```

- Để làm mới môi trường: xóa thư mục `.venv` và tạo lại theo các bước ở trên.

## Gợi ý phát triển

- Chạy các script debug từ `src/` để kiểm tra detector (`src/detector.py`) nếu cần.
- Kiểm tra `data/` để đảm bảo cấu trúc dữ liệu phù hợp khi huấn luyện hoặc kiểm thử.

---