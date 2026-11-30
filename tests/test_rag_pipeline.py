
from unittest.mock import MagicMock

from rag.pipeline import RAGPipeline


def create_pipeline():

    pipeline = RAGPipeline.__new__(RAGPipeline)

    pipeline.loader = MagicMock()
    pipeline.chunker = MagicMock()
    pipeline.embedder = MagicMock()
    pipeline.vector_store = MagicMock()
    pipeline.retriever = MagicMock()

    return pipeline


def test_index_documents():

    pipeline = create_pipeline()

    pipeline.loader.load_all.return_value = ["doc1", "doc2"]

    pipeline.chunker.split_documents.return_value = [
        MagicMock(content="chunk 1"),
        MagicMock(content="chunk 2"),
    ]

    pipeline.embedder.embed_documents.return_value = [
        [0.1, 0.2],
        [0.3, 0.4],
    ]

    pipeline.vector_store.add_chunks.return_value = 2

    result = pipeline.index_documents()

    assert result == {
        "documents_loaded": 2,
        "chunks_generated": 2,
        "chunks_indexed": 2,
    }


def test_index_empty_documents():

    pipeline = create_pipeline()

    pipeline.loader.load_all.return_value = []
    pipeline.chunker.split_documents.return_value = []

    result = pipeline.index_documents()

    assert result["documents_loaded"] == 0
    assert result["chunks_generated"] == 0
    assert result["chunks_indexed"] == 0

    pipeline.embedder.embed_documents.assert_not_called()


def test_retrieve():

    pipeline = create_pipeline()

    expected_results = [
        {"content": "Azure cost optimization", "similarity": 0.9}
    ]

    pipeline.retriever.search.return_value = expected_results

    result = pipeline.retrieve(
        "How to reduce Azure costs?",
        top_k=5,
    )

    assert result == expected_results

    pipeline.retriever.search.assert_called_once_with(
        query="How to reduce Azure costs?",
        top_k=5,
    )
