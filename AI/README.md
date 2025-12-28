# Hướng Dẫn Cài Đặt & Chạy Hệ thống AI Agent (Wellness Teacher)

Tài liệu này hướng dẫn chi tiết cách thiết lập môi trường và khởi chạy hệ thống AI Backend.

## 1. Yêu cầu hệ thống (Prerequisites)

Đảm bảo bạn đã cài đặt các công cụ sau:

*   [**Docker Desktop**](https://www.docker.com/products/docker-desktop/) (để chạy MinIO, Qdrant, Redis, Postgres).
*   [**Anaconda**](https://www.anaconda.com/download) hoặc [**Miniconda**](https://docs.anaconda.com/miniconda/) (để quản lý môi trường Python).
*   **Git Bash** hoặc **PowerShell** (trên Windows).

## 2. Cấu trúc thư mục

```text
AI/
├── app/                # Source code chính
├── docker-compose.yml  # Định nghĩa các services vệ tinh
├── requirements.txt    # Danh sách thư viện Python
├── .env                # Biến môi trường
├── alembic.ini         # Cấu hình Migration DB
├── start_server.py     # Script chạy server
└── README.md           # Hướng dẫn này
```

## 3. Thiết lập Hạ tầng (Docker)

Mở terminal tại thư mục `AI` và chạy lệnh sau để khởi động Database, Vector DB, Cache và Object Storage:

```bash
docker-compose up -d
```

Kiểm tra trạng thái các container:

```bash
docker ps
```

*Đảm bảo các service `postgres-db`, `minio`, `qdrant`, `redis` đều đang chạy (Up).*

## 4. Cấu hình Môi trường Python (Conda)

1.  **Tạo môi trường ảo**:
    ```bash
    conda create -n wellness-ai python=3.11 -y
    ```

2.  **Kích hoạt môi trường**:
    ```bash
    conda activate wellness-ai
    ```

3.  **Cài đặt thư viện**:
    ```bash
    pip install -r requirements.txt
    ```

## 5. Cấu hình Biến môi trường (.env)

Mở file `.env` và cập nhật các thông tin quan trọng nếu cần (mặc định đã được cấu hình cho Localhost):

*   `CHAT_API_KEY`: **BẮT BUỘC**. Điền API Key của Gemini/OpenAI/Grok vào đây.
*   `OLLAMA_BASE_URL`: Địa chỉ server embedding (đang trỏ về IP `222.253.80.30`).
*   `FUNCTION_OLLAMA_URL`: Địa chỉ chạy Function calling model (Localhost).

## 6. Khởi tạo Cơ sở dữ liệu

Lần đầu chạy, bạn cần tạo bảng và dữ liệu mẫu:

1.  **Chạy Migration (Tạo bảng)**:
    ```bash
    alembic upgrade head
    ```

2.  **Tạo dữ liệu User Admin (Seeding)**:
    ```bash
    python -m app.initial_data
    ```

    *   Tài khoản tạo ra: `admin@example.com`
    *   Mật khẩu: `admin`

## 7. Chạy Server

Có 2 cách để chạy Back-end API:

### Cách 1: Dùng script có sẵn (Recommended)

```bash
python start_server.py
```

### Cách 2: Dùng lệnh uvicorn/fastapi thủ công

```bash
fastapi dev app/main.py
```

Server sẽ khởi động tại: **`http://127.0.0.1:8000`**

*   **API Documentation**: Truy cập [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) để xem và test API.

## 8. Kiểm thử & Vận hành

### Chạy kịch bản kiểm thử tự động (End-to-End)

Script này sẽ tự động Login -> Upload file -> Hỏi đáp Chatbot -> Xóa file.

```bash
python test_flow.py
```

### Các tính năng chính cần test trên Swagger UI

1.  **Auth**: `POST /api/v1/auth/login` (Lấy Token). Click nút **Authorize** ở góc trên bên phải Swagger và nhập Token để mở khóa các API khác.
2.  **Upload Tài liệu**: `POST /api/v1/documents/upload` (Upload file PDF/Docx).
3.  **Chat**: `POST /api/v1/chat/` (Gửi tin nhắn hỏi đáp dựa trên tài liệu đã upload).
4.  **Admin Stats**: `GET /api/v1/stats/` (Xem thống kê hệ thống).
