import os

from ai_service import AVAILABLE_TASKS, answer_document_question, process_text
from document_service import extract_text_from_file


def print_menu():
    """Hiển thị menu chức năng CLI."""
    print("\n==============================")
    print("       AI ASSISTANT")
    print("==============================")

    for idx, task_name in enumerate(AVAILABLE_TASKS, start=1):
        print(f"{idx}. {task_name}")

    doc_option = len(AVAILABLE_TASKS) + 1
    print(f"{doc_option}. Hỏi đáp tài liệu (.txt, .md, .pdf)")
    print("0. Thoát")
    return doc_option


def handle_document_qa():
    """Xử lý hỏi đáp tài liệu từ đường dẫn tệp trên CLI."""
    file_path = input("\nNhập đường dẫn tệp (.txt, .md, .pdf): ").strip().strip('"')
    if not file_path or not os.path.isfile(file_path):
        print("Không tìm thấy tệp!")
        return

    try:
        with open(file_path, "rb") as file:
            content = file.read()

        doc_text = extract_text_from_file(file_path, content)
        question = input("Nhập câu hỏi về tài liệu: ").strip()
        if not question:
            print("Câu hỏi không được để trống!")
            return

        print("\nAI đang phân tích tài liệu...")
        answer = answer_document_question(doc_text, question)

        print("\n========== CÂU TRẢ LỜI ==========")
        print(answer)
        print("=================================")
    except Exception as error:
        print("\nĐã xảy ra lỗi:", error)


def main():
    while True:
        doc_option = print_menu()
        choice = input("\nChọn chức năng: ").strip()

        if choice == "0":
            print("Tạm biệt!")
            break

        if not choice.isdigit():
            print("Lựa chọn không hợp lệ!")
            continue

        choice_num = int(choice)

        if choice_num == doc_option:
            handle_document_qa()
            continue

        if not (1 <= choice_num <= len(AVAILABLE_TASKS)):
            print("Lựa chọn không hợp lệ!")
            continue

        task = AVAILABLE_TASKS[choice_num - 1]
        text = input("\nNhập văn bản cần xử lý: ").strip()

        if not text:
            print("Văn bản không được để trống!")
            continue

        try:
            print("\nAI đang xử lý...")
            result = process_text(text, task)

            print("\n========== KẾT QUẢ ==========")
            print(result)
            print("=============================")

        except Exception as error:
            print("\nĐã xảy ra lỗi:", error)


if __name__ == "__main__":
    main()
