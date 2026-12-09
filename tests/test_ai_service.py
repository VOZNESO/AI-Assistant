from unittest.mock import MagicMock, patch

import pytest

import ai_service


def test_process_text_missing_api_key(monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    with pytest.raises(ValueError, match="API Key"):
        ai_service.process_text("Xin chao", "Tóm tắt văn bản")


def test_process_text_empty_input(monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "test-key")
    with pytest.raises(ValueError, match="de trong"):
        ai_service.process_text("   ", "Tóm tắt văn bản")


def test_process_text_invalid_task(monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "test-key")
    with pytest.raises(ValueError, match="khong hop le"):
        ai_service.process_text("Noi dung", "Tac vu khong ton tai")


def test_process_text_calls_gemini_and_closes_client(monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "test-key")

    mock_response = MagicMock()
    mock_response.output_text = "Ket qua tom tat"
    mock_client = MagicMock()
    mock_client.interactions.create.return_value = mock_response

    with patch("ai_service.genai.Client", return_value=mock_client) as mock_ctor:
        result = ai_service.process_text("Day la van ban mau", "Tóm tắt văn bản")

    assert result == "Ket qua tom tat"
    mock_ctor.assert_called_once_with(api_key="test-key")
    mock_client.interactions.create.assert_called_once()
    call_kwargs = mock_client.interactions.create.call_args.kwargs
    assert call_kwargs["model"] == ai_service.MODEL
    assert "Day la van ban mau" in call_kwargs["input"]
    assert call_kwargs["store"] is False
    mock_client.close.assert_called_once()


def test_answer_document_question_validation(monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "test-key")
    with pytest.raises(ValueError, match="tai lieu"):
        ai_service.answer_document_question("", "Cau hoi?")
    with pytest.raises(ValueError, match="Cau hoi"):
        ai_service.answer_document_question("Noi dung tai lieu", "   ")


def test_answer_document_question_calls_gemini(monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "test-key")

    mock_response = MagicMock()
    mock_response.output_text = "Tai lieu noi ve Python."
    mock_client = MagicMock()
    mock_client.interactions.create.return_value = mock_response

    with patch("ai_service.genai.Client", return_value=mock_client):
        answer = ai_service.answer_document_question(
            "Python la ngon ngu lap trinh manh me.",
            "Tai lieu noi ve ngon ngu nao?"
        )

    assert answer == "Tai lieu noi ve Python."
    call_kwargs = mock_client.interactions.create.call_args.kwargs
    assert "Python la ngon ngu lap trinh manh me." in call_kwargs["input"]
    assert "Tai lieu noi ve ngon ngu nao?" in call_kwargs["input"]
    mock_client.close.assert_called_once()
