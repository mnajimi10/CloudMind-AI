
from pathlib import Path

import pytest

from rag.document_loader import DocumentLoader


def test_load_markdown_file(tmp_path):
    knowledge_base = tmp_path / "knowledge"
    knowledge_base.mkdir()

    file_path = knowledge_base / "azure.md"
    file_path.write_text(
        "# Azure\nCost optimization guide.",
        encoding="utf-8",
    )

    loader = DocumentLoader(knowledge_base)
    document = loader.load_file(file_path)

    assert document.source == "azure.md"
    assert document.file_type == "md"
    assert "Cost optimization" in document.content


def test_load_all_documents(tmp_path):
    knowledge_base = tmp_path / "knowledge"
    knowledge_base.mkdir()

    (knowledge_base / "first.md").write_text(
        "First document",
        encoding="utf-8",
    )
    (knowledge_base / "second.txt").write_text(
        "Second document",
        encoding="utf-8",
    )

    loader = DocumentLoader(knowledge_base)
    documents = loader.load_all()

    assert len(documents) == 2


def test_reject_unsupported_extension(tmp_path):
    knowledge_base = tmp_path / "knowledge"
    knowledge_base.mkdir()

    file_path = knowledge_base / "document.pdf"
    file_path.write_text("PDF placeholder", encoding="utf-8")

    loader = DocumentLoader(knowledge_base)

    with pytest.raises(ValueError):
        loader.load_file(file_path)


def test_reject_file_outside_knowledge_base(tmp_path):
    knowledge_base = tmp_path / "knowledge"
    knowledge_base.mkdir()

    external_file = tmp_path / "external.md"
    external_file.write_text("External document", encoding="utf-8")

    loader = DocumentLoader(knowledge_base)

    with pytest.raises(ValueError):
        loader.load_file(external_file)


def test_reject_empty_document(tmp_path):
    knowledge_base = tmp_path / "knowledge"
    knowledge_base.mkdir()

    file_path = knowledge_base / "empty.md"
    file_path.write_text("", encoding="utf-8")

    loader = DocumentLoader(knowledge_base)

    with pytest.raises(ValueError):
        loader.load_file(file_path)
