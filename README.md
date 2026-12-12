# Thiệp cưới online Mạnh & Thủy

## Triển khai Streamlit Community Cloud
1. Upload toàn bộ nội dung thư mục này lên repository GitHub (nhánh `main`).
2. Di chuyển `beautiful-in-white.mp3` từ thư mục gốc GitHub vào `static/`.
3. Trong Streamlit Community Cloud chọn repository, branch `main`, main file `app.py`.
4. Deploy ứng dụng.

## Cấu trúc quan trọng
- `app.py`: ứng dụng Streamlit.
- `index.html`: thiệp cưới responsive, album 2 ảnh và điều khiển nhạc.
- `static/beautiful-in-white.mp3`: file nhạc nền (bạn cần đặt vào thư mục này).
- `.streamlit/config.toml`: bật static file serving.

Lưu ý: trình duyệt có thể chặn tự phát nhạc có tiếng. Thiệp sẽ thử tự phát và có nút bật nhạc / phát khi khách nhấn mở thiệp.
