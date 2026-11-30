
from dataclasses import dataclass
from pathlib import Path


@dataclass
class Document:
    content: str
    source: str
    file_type: str
    file_path: str

    def to_dict(self) -> dict:
        return {
            "content": self.content,
            "metadata": {
                "source": self.source,
                "file_type": self.file_type,
                "file_path": self.file_path,
            },
        }
