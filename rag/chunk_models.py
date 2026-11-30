
from dataclasses import dataclass


@dataclass
class Chunk:
    chunk_id: str
    content: str
    metadata: dict

    def to_dict(self) -> dict:
        return {
            "chunk_id": self.chunk_id,
            "content": self.content,
            "metadata": self.metadata,
        }
