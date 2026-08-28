from dataclasses import dataclass
from pathlib import Path
import re


@dataclass(frozen=True)
class DocumentChunk:
    text: str
    source: str
    section: str


class KnowledgeBase:
    def __init__(self, data_dir: str | Path):
        self.data_dir = Path(data_dir)

    def load(self) -> list[DocumentChunk]:
        chunks: list[DocumentChunk] = []

        for path in sorted(self.data_dir.glob("*.md")):
            chunks.extend(self._parse_markdown(path))

        if not chunks:
            raise ValueError(f"No Markdown knowledge-base documents found in {self.data_dir}")

        return chunks

    @staticmethod
    def _parse_markdown(path: Path) -> list[DocumentChunk]:
        text = path.read_text(encoding="utf-8")
        current_section = "General"
        chunks: list[DocumentChunk] = []

        for block in re.split(r"\n\s*\n", text):
            block = block.strip()
            if not block:
                continue

            heading_match = re.match(r"^#{1,6}\s+(.+)$", block)
            if heading_match:
                current_section = heading_match.group(1).strip()
                remainder = block[heading_match.end():].strip()
                if not remainder:
                    continue
                block = remainder

            chunks.append(
                DocumentChunk(
                    text=block,
                    source=path.name,
                    section=current_section,
                )
            )

        return chunks
