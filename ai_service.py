
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = "gemini-3.8-flash"


def process_text(text, task):
    """Xu ly van ban bang Gemini AI."""

    if not API_KEY:
        raise ValueError("Khong tim thay API Key!")

    prompts = {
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
        )
    }

    if task not in prompts:
        raise ValueError("Chuc nang khong hop le!")

    client = genai.Client(api_key=API_KEY)

    try:
        response = client.interactions.create(
            model=MODEL,
            input=prompts[task] + text,
            store=False
        )

        return response.output_text

    finally:
        client.close()
