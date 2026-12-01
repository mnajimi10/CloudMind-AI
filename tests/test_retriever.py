import pytest

from rag.retriever import Retriever


class FakeEmbedder:

    def embed_query(self, query):
        return [0.1, 0.2, 0.3]


def test_invalid_empty_query():

    retriever = Retriever(FakeEmbedder())

    with pytest.raises(ValueError):
        retriever.search("")


def test_invalid_top_k():

    retriever = Retriever(FakeEmbedder())

    with pytest.raises(ValueError):
        retriever.search("Azure costs", top_k=0)


def test_invalid_similarity_threshold():

    retriever = Retriever(FakeEmbedder())

    with pytest.raises(ValueError):
        retriever.search(
            "Azure costs",
            min_similarity=1.5,
        )