from ai_service import AVAILABLE_TASKS, process_text


def print_menu():
    """Hiển thị menu chức năng CLI."""
    print("\n==============================")
    print("       AI ASSISTANT")
    print("==============================")

    for idx, task_name in enumerate(AVAILABLE_TASKS, start=1):
        print(f"{idx}. {task_name}")

    print("0. Thoát")


def main():
    while True:
        print_menu()
        choice = input("\nChọn chức năng: ").strip()

        if choice == "0":
            print("Tạm biệt!")
            break

        if not choice.isdigit():
            print("Lựa chọn không hợp lệ!")
            continue

        choice_num = int(choice)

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
