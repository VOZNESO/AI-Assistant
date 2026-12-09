
import os
from dotenv import load_dotenv
from google import genai


# Load API Key
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = "gemini-3.8-flash"


def connect_ai():
    """Tạo kết nối với Gemini."""

    if not API_KEY:
        raise ValueError("Khong tim thay GEMINI_API_KEY trong file .env")

    return genai.Client(api_key=API_KEY)


def process_text(client, text, task):
    """Xử lý văn bản theo chức năng được chọn."""

    prompts = {
        "1": (
            "Hãy tóm tắt văn bản sau bằng tiếng Việt. "
            "Giữ lại những thông tin quan trọng:\n\n"
        ),
        "2": (
            "Hãy dịch văn bản sau sang tiếng Anh. "
            "Giữ nguyên ý nghĩa của nội dung:\n\n"
        ),
        "3": (
            "Hãy viết lại văn bản sau cho rõ ràng, "
            "tự nhiên và chuyên nghiệp hơn:\n\n"
        ),
        "4": (
            "Hãy phân tích văn bản sau bằng tiếng Việt. "
            "Trình bày chủ đề, các ý chính và kết luận:\n\n"
        )
    }

    if task not in prompts:
        return "Chuc nang khong hop le."

    prompt = prompts[task] + text

    response = client.interactions.create(
        model=MODEL,
        input=prompt,
        store=False
    )

    return response.output_text


def main():
    print("==============================")
    print("       AI ASSISTANT")
    print("==============================")

    print("1. Tom tat van ban")
    print("2. Dich sang tieng Anh")
    print("3. Viet lai van ban")
    print("4. Phan tich van ban")
    print("0. Thoat")

    task = input("\nChon chuc nang: ").strip()

    if task == "0":
        print("Tam biet!")
        return

    if task not in ["1", "2", "3", "4"]:
        print("Lua chon khong hop le!")
        return

    text = input("\nNhap van ban can xu ly: ").strip()

    if not text:
        print("Van ban khong duoc de trong!")
        return

    client = None

    try:
        client = connect_ai()

        print("\nAI dang xu ly...")
        result = process_text(client, text, task)

        print("\n========== KET QUA ==========")
        print(result)
        print("=============================")

    except Exception as error:
        print("\nDa xay ra loi:", error)

    finally:
        if client:
            client.close()


if __name__ == "__main__":
    main()
