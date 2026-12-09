import streamlit as st

from ai_service import AVAILABLE_TASKS, answer_document_question, process_text
from document_service import chunk_text, extract_text_from_file

st.set_page_config(
    page_title="AI Assistant",
    page_icon="🤖",
    layout="centered"
)

# Tiêu đề
st.title("🤖 AI Assistant")
st.caption("Your personal AI-powered text & document assistant")

tab_text, tab_doc = st.tabs(["✨ Xử lý văn bản", "📄 Hỏi đáp tài liệu"])

with tab_text:
    task = st.selectbox(
        "Chọn chức năng AI",
        AVAILABLE_TASKS
    )

    uploaded_text_file = st.file_uploader(
        "Tải tệp văn bản lên nếu muốn (.txt, .md, .pdf)",
        type=["txt", "md", "pdf"],
        key="text_uploader"
    )

    if uploaded_text_file is not None:
        file_id = f"{uploaded_text_file.name}:{uploaded_text_file.size}"
        if st.session_state.get("last_loaded_text_file") != file_id:
            try:
                extracted = extract_text_from_file(
                    uploaded_text_file.name,
                    uploaded_text_file.getvalue()
                )
                st.session_state.input_text = extracted
                st.session_state.last_loaded_text_file = file_id
                st.success(f"Đã nạp nội dung từ `{uploaded_text_file.name}`!")
            except Exception as error:
                st.error(f"Không thể đọc tệp: {error}")

    text = st.text_area(
        "Nhập nội dung cần xử lý",
        height=200,
        placeholder="Nhập văn bản của bạn tại đây hoặc tải tệp lên ở trên...",
        key="input_text"
    )

    word_count = len(text.split())
    char_count = len(text)

    col1, col2 = st.columns(2)
    with col1:
        st.metric("Số từ", word_count)
    with col2:
        st.metric("Số ký tự", char_count)

    st.divider()

    col1, col2 = st.columns(2)
    with col1:
        process_button = st.button(
            "✨ Xử lý bằng AI",
            use_container_width=True
        )
    with col2:
        clear_button = st.button(
            "🗑️ Xóa nội dung",
            use_container_width=True
        )

    if clear_button:
        st.session_state.input_text = ""
        st.session_state.pop("result", None)
        st.session_state.pop("last_loaded_text_file", None)
        st.rerun()

    if process_button:
        if not text.strip():
            st.warning("Vui lòng nhập nội dung trước!")
        else:
            try:
                with st.spinner("AI đang xử lý..."):
                    result = process_text(text, task)

                st.session_state.result = result
                st.success("Xử lý thành công!")
            except Exception as error:
                st.error(f"Đã xảy ra lỗi: {error}")

    if "result" in st.session_state:
        st.divider()
        st.subheader("📄 Kết quả")
        st.write(st.session_state.result)
        st.download_button(
            label="📥 Tải kết quả xuống",
            data=st.session_state.result,
            file_name="ai_result.txt",
            mime="text/plain",
            use_container_width=True
        )

with tab_doc:
    doc_file = st.file_uploader(
        "Tải tài liệu cần hỏi đáp (.txt, .md, .pdf)",
        type=["txt", "md", "pdf"],
        key="doc_qa_uploader"
    )

    if doc_file is not None:
        try:
            doc_text = extract_text_from_file(doc_file.name, doc_file.getvalue())
            chunks = chunk_text(doc_text)

            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Số từ", len(doc_text.split()))
            with col2:
                st.metric("Số ký tự", len(doc_text))
            with col3:
                st.metric("Số đoạn (chunks)", len(chunks))

            with st.expander("👀 Xem trước nội dung tài liệu"):
                preview = doc_text[:2000]
                if len(doc_text) > 2000:
                    preview += "\n\n... (đã rút gọn hiển thị)"
                st.text(preview)

            question = st.text_input(
                "Đặt câu hỏi về tài liệu",
                placeholder="Ví dụ: Tài liệu này nói về vấn đề chính nào?"
            )

            if st.button("🔍 Hỏi AI về tài liệu", use_container_width=True):
                if not question.strip():
                    st.warning("Vui lòng nhập câu hỏi trước!")
                else:
                    try:
                        with st.spinner("Đang phân tích tài liệu và trả lời..."):
                            answer = answer_document_question(doc_text, question)

                        st.session_state.doc_answer = answer
                        st.success("Đã có câu trả lời!")
                    except Exception as error:
                        st.error(f"Đã xảy ra lỗi: {error}")

            if "doc_answer" in st.session_state:
                st.divider()
                st.subheader("💡 Câu trả lời từ tài liệu")
                st.write(st.session_state.doc_answer)
                st.download_button(
                    label="📥 Tải câu trả lời xuống",
                    data=st.session_state.doc_answer,
                    file_name="document_qa_answer.txt",
                    mime="text/plain",
                    use_container_width=True
                )
        except Exception as error:
            st.error(f"Không thể đọc tài liệu: {error}")

st.divider()
st.caption("AI Assistant - Personal Project")
