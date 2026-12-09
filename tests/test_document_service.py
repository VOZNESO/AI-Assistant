from unittest.mock import MagicMock, patch

import pytest

from document_service import (
    chunk_text,
    extract_text_from_file,
    select_relevant_chunks,
)


def test_extract_text_from_txt_and_md():
    assert extract_text_from_file("notes.txt", b"Xin chao Python") == "Xin chao Python"
    assert extract_text_from_file("README.MD", b"# Tieu de\nNoi dung") == "# Tieu de\nNoi dung"


def test_extract_text_from_pdf():
    mock_page_1 = MagicMock()
    mock_page_1.extract_text.return_value = "Trang 1"
    mock_page_2 = MagicMock()
    mock_page_2.extract_text.return_value = "Trang 2"

    mock_reader = MagicMock()
    mock_reader.pages = [mock_page_1, mock_page_2]

    with patch("document_service.PdfReader", return_value=mock_reader):
        result = extract_text_from_file("sample.pdf", b"%PDF-1.4 fake")

    assert result == "Trang 1\n\nTrang 2"


def test_extract_text_unsupported_extension():
    with pytest.raises(ValueError, match="Định dạng tệp không được hỗ trợ"):
        extract_text_from_file("image.png", b"123")


def test_extract_text_empty_file():
    with pytest.raises(ValueError, match="trống"):
        extract_text_from_file("empty.txt", b"")


def test_extract_text_whitespace_only():
    with pytest.raises(ValueError, match="Không trích xuất được"):
        extract_text_from_file("blank.txt", b"   \n\t  ")


def test_chunk_text_splits_with_overlap():
    text = "A" * 100
    chunks = chunk_text(text, chunk_size=40, overlap=10)
    assert len(chunks) == 3
    assert len(chunks[0]) == 40
    assert len(chunks[1]) == 40
    assert len(chunks[2]) == 40


def test_chunk_text_invalid_params():
    with pytest.raises(ValueError):
        chunk_text("abc", chunk_size=0, overlap=0)
    with pytest.raises(ValueError):
        chunk_text("abc", chunk_size=10, overlap=10)


def test_select_relevant_chunks_prefers_matching_keywords():
    chunks = [
        "Thời tiết hôm nay có nắng nhẹ.",
        "Python là ngôn ngữ lập trình phổ biến cho AI.",
        "Hà Nội có nhiều món ăn ngon.",
        "Streamlit giúp xây dựng web app nhanh bằng Python.",
    ]
    selected = select_relevant_chunks(chunks, "Python Streamlit web", top_k=2)
    assert selected == [
        "Python là ngôn ngữ lập trình phổ biến cho AI.",
        "Streamlit giúp xây dựng web app nhanh bằng Python.",
    ]


def test_select_relevant_chunks_empty_input():
    assert select_relevant_chunks([], "bất kỳ") == []
