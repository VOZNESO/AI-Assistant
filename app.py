
import streamlit as st
from ai_service import process_text

st.set_page_config(
    page_title="AI Assistant",
    page_icon="🤖",
    layout="centered"
)

# Tiêu đề
st.title("🤖 AI Assistant")
st.caption("Your personal AI-powered text assistant")

st.divider()

# Chọn chức năng
task = st.selectbox(
    "Chọn chức năng AI",
    [
        "Tóm tắt văn bản",
        "Dịch sang tiếng Anh",
        "Viết lại văn bản",
        "Phân tích văn bản"
    ]
)

# Ô nhập văn bản
text = st.text_area(
    "Nhập nội dung cần xử lý",
    height=200,
    placeholder="Nhập văn bản của bạn tại đây...",
    key="input_text"
)

# Thống kê văn bản
word_count = len(text.split())
char_count = len(text)

col1, col2 = st.columns(2)

with col1:
    st.metric("Số từ", word_count)

with col2:
    st.metric("Số ký tự", char_count)

st.divider()

# Các nút chức năng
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

# Xóa nội dung
if clear_button:
    st.session_state.input_text = ""
    st.session_state.pop("result", None)
    st.rerun()

# Xử lý AI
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

# Hiển thị kết quả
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

st.divider()
st.caption("AI Assistant - Personal Project")
