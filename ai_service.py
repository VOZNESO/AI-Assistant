
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = "gemini-3.8-flash"

TASKS = {
    "Tóm tắt văn bản": (
        "Hãy tóm tắt văn bản sau bằng tiếng Việt, "
        "giữ lại các thông tin quan trọng:\n\n"
    ),
    "Dịch sang tiếng Anh": (
        "Hãy dịch văn bản sau sang tiếng Anh, "
        "giữ nguyên ý nghĩa:\n\n"
    ),
    "Viết lại văn bản": (
        "Hãy viết lại văn bản sau rõ ràng, "
        "tự nhiên và chuyên nghiệp hơn:\n\n"
    ),
    "Phân tích văn bản": (
        "Hãy phân tích văn bản sau bằng tiếng Việt, "
        "trình bày chủ đề và các ý chính:\n\n"
    ),
    "Kiểm tra chính tả & ngữ pháp": (
        "Hãy kiểm tra lỗi chính tả, ngữ pháp và dấu câu trong văn bản sau. "
        "Liệt kê các lỗi tìm thấy (nếu có) và đưa ra phiên bản đã sửa hoàn chỉnh:\n\n"
    ),
    "Trích xuất từ khóa": (
        "Hãy trích xuất các từ khóa và cụm từ quan trọng nhất từ văn bản sau, "
        "sắp xếp theo mức độ liên quan và giải thích ngắn gọn:\n\n"
    ),
    "Tạo tiêu đề": (
        "Hãy đề xuất 5 tiêu đề hấp dẫn, rõ ràng và phù hợp cho văn bản sau "
        "(kèm mô tả ngắn lý do chọn):\n\n"
    ),
}

AVAILABLE_TASKS = list(TASKS.keys())


def process_text(text, task):
    """Xử lý văn bản bằng Gemini AI theo chức năng được chọn."""

    if not API_KEY:
        raise ValueError("Khong tim thay API Key!")

    if not text or not text.strip():
        raise ValueError("Van ban khong duoc de trong!")

    if task not in TASKS:
        raise ValueError("Chuc nang khong hop le!")

    client = genai.Client(api_key=API_KEY)

    try:
        response = client.interactions.create(
            model=MODEL,
            input=TASKS[task] + text,
            store=False
        )

        return response.output_text

    finally:
        client.close()
