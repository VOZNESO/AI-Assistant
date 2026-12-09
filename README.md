# 🤖 AI Assistant

Trợ lý xử lý văn bản cá nhân sử dụng **Google Gemini AI** (`gemini-3.8-flash`), hỗ trợ cả giao diện web (**Streamlit**) và giao diện dòng lệnh (**CLI**).

---

## ✨ Tính năng chính

- **Tóm tắt văn bản**: Tóm tắt nội dung bằng tiếng Việt, giữ lại các thông tin quan trọng.
- **Dịch sang tiếng Anh**: Dịch văn bản sang tiếng Anh tự nhiên, giữ nguyên ý nghĩa.
- **Viết lại văn bản**: Chỉnh sửa câu chữ rõ ràng, tự nhiên và chuyên nghiệp hơn.
- **Phân tích văn bản**: Trình bày chủ đề, các ý chính và kết luận bằng tiếng Việt.
- **Kiểm tra chính tả & ngữ pháp**: Phát hiện lỗi chính tả, ngữ pháp, dấu câu và đề xuất bản sửa hoàn chỉnh.
- **Trích xuất từ khóa**: Lọc ra các từ khóa và cụm từ quan trọng nhất từ văn bản.
- **Tạo tiêu đề**: Đề xuất 5 tiêu đề hấp dẫn, rõ ràng và phù hợp cho văn bản.
- **Tải tệp & Hỏi đáp tài liệu (Document Q&A)**: Hỗ trợ tải lên tệp `.txt`, `.md`, `.pdf`, chia đoạn thông minh (chunking) và hỏi đáp trực tiếp trên nội dung tài liệu.
- **Thống kê văn bản trực tiếp** (Web UI): Đếm số từ và số ký tự theo thời gian thực.
- **Tải xuống kết quả** (Web UI): Xuất kết quả xử lý ra tệp `ai_result.txt`.

---

## 🗂️ Cấu trúc dự án

```text
AI-Assistant/
├── .github/
│   └── workflows/
│       └── ci.yml          # GitHub Actions CI (ruff + pytest)
├── tests/
│   ├── test_ai_service.py
│   └── test_document_service.py
├── app.py                  # Giao diện web Streamlit
├── ai_service.py           # Module kết nối và gọi Gemini AI
├── document_service.py     # Trích xuất văn bản (.txt, .md, .pdf) & chunking
├── main.py                 # Phiên bản giao diện dòng lệnh (CLI)
├── requirements.txt        # Danh sách thư viện Python cần thiết
├── .env.example            # Mẫu cấu hình biến môi trường
├── .gitignore              # Các tệp/thư mục bỏ qua khi commit Git
└── README.md               # Tài liệu hướng dẫn dự án
```

---

## ⚙️ Yêu cầu hệ thống

- **Python** 3.10 trở lên
- **Gemini API Key** (lấy tại [Google AI Studio](https://aistudio.google.com/))

---

## 🚀 Cài đặt và cấu hình

### 1. Clone repository

```bash
git clone <url-repository-cua-ban>
cd AI-Assistant
```

### 2. Tạo và kích hoạt môi trường ảo (khuyến nghị)

**Windows (PowerShell):**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Cài đặt thư viện phụ thuộc

```bash
pip install -r requirements.txt
```

### 4. Cấu hình biến môi trường

Sao chép tệp `.env.example` thành `.env` và điền API Key của bạn:

**Windows (PowerShell):**
```powershell
Copy-Item .env.example .env
```

**macOS / Linux:**
```bash
cp .env.example .env
```

Sau đó mở `.env` và cập nhật:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

> **Lưu ý bảo mật:** Tệp `.env` đã được thêm vào `.gitignore` để tránh lộ API Key khi đẩy mã nguồn lên GitHub.

---

## ▶️ Hướng dẫn sử dụng

### Chạy giao diện Web (Streamlit)

```bash
streamlit run app.py
```

Sau khi chạy, mở trình duyệt tại địa chỉ hiển thị trên terminal (mặc định là `http://localhost:8501`).

### Chạy giao diện dòng lệnh (CLI)

```bash
python main.py
```

Làm theo menu hiển thị trên terminal để chọn chức năng (`1`–`7`), hỏi đáp tài liệu (`8`), hoặc thoát (`0`).

---

## 🧪 Kiểm thử & Chất lượng mã nguồn

Dự án tích hợp **pytest** (kèm mock Gemini API) và **ruff** linter, đồng thời tự động chạy qua **GitHub Actions** (`.github/workflows/ci.yml`) khi push/PR lên nhánh `main`:

```bash
# Kiểm tra code style
ruff check .

# Chạy unit tests
pytest -v
```

---

## 🛠️ Công nghệ sử dụng

- [Google GenAI SDK (`google-genai`)](https://pypi.org/project/google-genai/) — Gọi mô hình `gemini-3.8-flash`
- [Streamlit](https://streamlit.io/) — Xây dựng giao diện web tương tác
- [python-dotenv](https://pypi.org/project/python-dotenv/) — Quản lý biến môi trường từ tệp `.env`

