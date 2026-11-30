
CREATE EXTENSION IF NOT EXISTS vector;

CREATE TABLE IF NOT EXISTS rag_chunks (
    chunk_id TEXT PRIMARY KEY,

    content TEXT NOT NULL,

    embedding VECTOR(384) NOT NULL,

    source TEXT NOT NULL,

    metadata JSONB NOT NULL DEFAULT '{}'::jsonb,

    created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- Index for semantic similarity search
CREATE INDEX IF NOT EXISTS idx_rag_chunks_embedding
ON rag_chunks
USING hnsw (embedding vector_cosine_ops);

-- Index for filtering documents by source
CREATE INDEX IF NOT EXISTS idx_rag_chunks_source
ON rag_chunks (source);
