import io
import os
import re

from pypdf import PdfReader

SUPPORTED_EXTENSIONS = (".txt", ".md", ".pdf")


def extract_text_from_file(filename, content):
    """Trích xuất văn bản từ tệp .txt, .md hoặc .pdf."""
    if not filename:
        raise ValueError("Tên tệp không hợp lệ!")

    _, ext = os.path.splitext(filename.lower())
    if ext not in SUPPORTED_EXTENSIONS:
        supported = ", ".join(SUPPORTED_EXTENSIONS)
        raise ValueError(f"Định dạng tệp không được hỗ trợ. Chỉ hỗ trợ: {supported}")

    if not content:
        raise ValueError("Tệp tải lên đang trống!")

    if ext in (".txt", ".md"):
        text = content.decode("utf-8-sig", errors="replace")
    else:
        reader = PdfReader(io.BytesIO(content))
        pages = [page.extract_text() or "" for page in reader.pages]
        text = "\n\n".join(page.strip() for page in pages if page.strip())

    cleaned = text.strip()
    if not cleaned:
        raise ValueError("Không trích xuất được nội dung văn bản từ tệp!")

    return cleaned


def chunk_text(text, chunk_size=1200, overlap=150):
    """Chia văn bản thành các đoạn nhỏ có phần gối đầu để phục vụ hỏi đáp."""
    if chunk_size <= 0:
        raise ValueError("chunk_size phải lớn hơn 0!")
    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("overlap phải nằm trong khoảng [0, chunk_size)!")

    cleaned = (text or "").strip()
    if not cleaned:
        return []

    chunks = []
    start = 0
    step = chunk_size - overlap

    while start < len(cleaned):
        end = start + chunk_size
        chunks.append(cleaned[start:end].strip())
        if end >= len(cleaned):
            break
        start += step

    return [chunk for chunk in chunks if chunk]


def select_relevant_chunks(chunks, question, top_k=4):
    """Chọn các đoạn văn bản liên quan nhất tới câu hỏi theo mức độ trùng từ khóa."""
    if not chunks:
        return []
    if top_k <= 0:
        raise ValueError("top_k phải lớn hơn 0!")

    keywords = {
        word for word in re.findall(r"\w+", (question or "").lower())
        if len(word) >= 2
    }

    if not keywords:
        return chunks[:top_k]

    scored = []
    for idx, chunk in enumerate(chunks):
        chunk_words = set(re.findall(r"\w+", chunk.lower()))
        score = len(keywords & chunk_words)
        scored.append((score, idx, chunk))

    scored.sort(key=lambda item: (-item[0], item[1]))
    top_items = sorted(scored[:top_k], key=lambda item: item[1])
    return [item[2] for item in top_items]
