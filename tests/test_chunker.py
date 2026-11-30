
import pytest

from rag.models import Document
from rag.chunker import TextChunker


@pytest.fixture
def sample_document():
    content = " ".join(
        f"word{i}" for i in range(450)
    )

    return Document(
        content=content,
        source="sample.md",
        file_type="md",
        file_path="data/knowledge_base/sample.md",
    )


def test_chunker_generates_multiple_chunks(sample_document):
    chunker = TextChunker(
        chunk_size=200,
        chunk_overlap=40,
    )

    chunks = chunker.split_document(sample_document)

    assert len(chunks) == 3


def test_chunk_size_is_respected(sample_document):
    chunker = TextChunker(
        chunk_size=200,
        chunk_overlap=40,
    )

    chunks = chunker.split_document(sample_document)

    for chunk in chunks:
        assert len(chunk.content.split()) <= 200


def test_chunk_overlap(sample_document):
    chunker = TextChunker(
        chunk_size=200,
        chunk_overlap=40,
    )

    chunks = chunker.split_document(sample_document)

    first_words = chunks[0].content.split()
    second_words = chunks[1].content.split()

    assert first_words[-40:] == second_words[:40]


def test_invalid_chunk_size():
    with pytest.raises(ValueError):
        TextChunker(chunk_size=0)


def test_invalid_overlap():
    with pytest.raises(ValueError):
        TextChunker(
            chunk_size=100,
            chunk_overlap=100,
        )


def test_empty_document():
    document = Document(
        content="   ",
        source="empty.md",
        file_type="md",
        file_path="data/knowledge_base/empty.md",
    )

    chunker = TextChunker()

    assert chunker.split_document(document) == []
