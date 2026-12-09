import os

from dotenv import load_dotenv
from google import genai

from document_service import chunk_text, select_relevant_chunks

load_dotenv()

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


def _call_gemini(prompt):
    """Gửi prompt tới Gemini API và trả về kết quả văn bản."""
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("Khong tim thay API Key!")

    client = genai.Client(api_key=api_key)
    try:
        response = client.interactions.create(
            model=MODEL,
            input=prompt,
            store=False
        )
        return response.output_text
    finally:
        client.close()


def process_text(text, task):
    """Xử lý văn bản bằng Gemini AI theo chức năng được chọn."""
    if not text or not text.strip():
        raise ValueError("Van ban khong duoc de trong!")

    if task not in TASKS:
        raise ValueError("Chuc nang khong hop le!")

    return _call_gemini(TASKS[task] + text)


def answer_document_question(document_text, question):
    """Trả lời câu hỏi dựa trên nội dung tài liệu được cung cấp."""
    if not document_text or not document_text.strip():
        raise ValueError("Noi dung tai lieu khong duoc de trong!")

    if not question or not question.strip():
        raise ValueError("Cau hoi khong duoc de trong!")

    chunks = chunk_text(document_text)
    relevant_chunks = select_relevant_chunks(chunks, question, top_k=4)
    context = "\n\n---\n\n".join(relevant_chunks)

    prompt = (
        "Bạn là trợ lý AI phân tích tài liệu. Hãy trả lời câu hỏi dựa trên "
        "các đoạn trích tài liệu dưới đây bằng tiếng Việt. Nếu tài liệu không "
        "chứa thông tin để trả lời, hãy nói rõ là không tìm thấy trong tài liệu.\n\n"
        f"=== NỘI DUNG TÀI LIỆU ===\n{context}\n\n"
        f"=== CÂU HỎI ===\n{question}"
    )

    return _call_gemini(prompt)
