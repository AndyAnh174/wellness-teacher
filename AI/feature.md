Để xây dựng một hệ thống **AI Agent Chatbot** chuyên nghiệp, có khả năng vừa "hiểu" nội dung vừa "quản lý" tài liệu cho cộng đồng, bạn cần các nhóm tính năng (Features) sau đây:

---

## 1. Nhóm tính năng dành cho Người dùng (User Features)

Đây là giao diện mà mọi người sẽ tiếp cận.

* **Hỏi đáp thông minh (RAG Chat):** Chatbot trả lời dựa trên kho tài liệu bạn đã cung cấp, có trích dẫn nguồn (ví dụ: "Theo trang 5 của sổ tay..."). 
* **Yêu cầu cung cấp tài liệu (Document Retrieval):** Khi người dùng nói "Gửi cho tôi file PDF gốc" hoặc tương tự hoặc có thể bạn gợi ý tài liệu bạn có, Agent sẽ nhận diện ý định và cung cấp đường dẫn tải xuống trực tiếp.
* **Chế độ Agent (Multi-modal):** Không chỉ trả lời văn bản, Agent có thể tóm tắt tài liệu, lập bảng so sánh hoặc tạo kế hoạch hành động từ tài liệu đó.
* **Lịch sử trò chuyện (Chat History):** Lưu lại các cuộc hội thoại để người dùng có thể xem lại khi cần (yêu cầu đăng nhập).
* **Phản hồi chất lượng (Feedback Loop):** Người dùng có thể nhấn Like/Dislike để Admin biết câu trả lời nào của AI chưa chuẩn.

---

## 2. Nhóm tính năng dành cho Quản trị viên (Admin Dashboard)

Đây là nơi bạn kiểm soát "bộ não" của con bot.

* **Quản lý kho tri thức (Knowledge Base Management):**
* Upload/Xóa các file tài liệu (PDF, Docx, CSV, URL).
* Tùy chỉnh cách AI "đọc" tài liệu (Chunking settings).
* Bật/Tắt các tài liệu nào được phép xuất hiện trong câu trả lời.


* **Cấu hình Agent (Prompt Engineering):** Thiết lập "tính cách" cho Bot (ví dụ: "Bạn là một chuyên gia tâm lý học, hãy trả lời nhẹ nhàng...").
* **Quản lý người dùng (User Management):** Phê duyệt tài khoản, xem danh sách những người đã tham gia hỏi đáp.
* **Hệ thống giám sát (Analytics & Logging):**
* Xem lịch sử chat của toàn bộ người dùng (để điều chỉnh dữ liệu).
* Thống kê các câu hỏi thường gặp (FAQs) để cập nhật tài liệu.


* **Quản lý API Key:** Kết nối với các model gemma3:27b (gemma-3-27b), functioncalling model functiongemma (ollama url:http://localhost:11434/), embedding bge-m3:567m (ollama url:http://222.253.80.30:11434/)

---

## 3. Nhóm tính năng Hệ thống & Kỹ thuật (Core Engine)

Những tính năng "ngầm" giúp chatbot thông minh và an toàn.

* **Xác thực & Phân quyền (Auth & Roles):**
* Phân chia rõ ròng quyền: **Super Admin** (toàn quyền), **Staff** (chỉnh sửa tài liệu), **User** (chỉ được hỏi).


* **Xử lý ngôn ngữ tự nhiên (NLP):** Khả năng hiểu tiếng Việt tốt, nhận diện được các câu hỏi lắt léo hoặc sai chính tả.
* **Hệ thống tìm kiếm Vector (Vector Search):** Tìm kiếm ngữ nghĩa cực nhanh trong hàng ngàn trang tài liệu.
* **Cổng tải xuống an toàn (Secure Download):** Chỉ cho phép lấy tài liệu khi Agent xác nhận người dùng có quyền hoặc đúng ngữ cảnh.

---
