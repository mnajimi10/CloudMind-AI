
import numpy as np
import pytest

from rag.embeddings import TextEmbedder


class FakeEmbeddingModel:

    def get_sentence_embedding_dimension(self):
        return 3

    def encode(
        self,
        texts,
        normalize_embeddings=True,
        convert_to_numpy=True,
        show_progress_bar=False,
    ):
        if isinstance(texts, str):
            return np.array([0.6, 0.8, 0.0])

        return np.array([
            [0.6, 0.8, 0.0]
            for _ in texts
        ])


def create_embedder():
    embedder = TextEmbedder.__new__(TextEmbedder)
    embedder.model_name = "fake-model"
    embedder.model = FakeEmbeddingModel()
    embedder.dimension = 3
    return embedder


def test_embedding_dimension():
    embedder = create_embedder()

    assert embedder.dimension == 3


def test_embed_documents():
    embedder = create_embedder()

    vectors = embedder.embed_documents([
        "Azure cost optimization",
        "Virtual machine optimization",
    ])

    assert len(vectors) == 2
    assert len(vectors[0]) == 3


def test_embed_query():
    embedder = create_embedder()

    vector = embedder.embed_query(
        "How to reduce cloud costs?"
    )

    assert len(vector) == 3


def test_empty_documents():
    embedder = create_embedder()

    assert embedder.embed_documents([]) == []


def test_empty_query():
    embedder = create_embedder()

    with pytest.raises(ValueError):
        embedder.embed_query("   ")


def test_empty_document_is_rejected():
    embedder = create_embedder()

    with pytest.raises(ValueError):
        embedder.embed_documents(["Azure", "   "])
