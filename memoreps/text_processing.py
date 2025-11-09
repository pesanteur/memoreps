"""Text processing utilities for document analysis."""

from typing import List, Tuple
import re

from memoreps.config import DEFAULT_CHUNK_SIZE, DEFAULT_CHUNK_OVERLAP, MIN_SECTION_LENGTH


class DocumentSection:
    """Represents a section of a document."""

    def __init__(
        self,
        id: str,
        title: str,
        level: int,
        start_index: int,
        end_index: int,
        content: str
    ):
        """
        Initialize a document section.

        Args:
            id: Unique identifier for the section.
            title: Section title/heading.
            level: Heading level (1-6).
            start_index: Starting character index in document.
            end_index: Ending character index in document.
            content: Section content text.
        """
        self.id = id
        self.title = title
        self.level = level
        self.start_index = start_index
        self.end_index = end_index
        self.content = content
        self.character_count = len(content)


def extract_document_sections(text: str) -> List[DocumentSection]:
    """
    Extract document sections by detecting headings.

    Supports markdown headers, ALL CAPS headings, numbered sections,
    and underlined headers.

    Args:
        text: Full document text.

    Returns:
        List of DocumentSection objects.
    """
    sections = []
    lines = text.split('\n')
    current_index = 0
    section_starts = []

    # Detect heading patterns
    for line_index, line in enumerate(lines):
        trimmed = line.strip()

        # Markdown headers (# Header, ## Header, etc.)
        md_match = re.match(r'^(#{1,6})\s+(.+)$', trimmed)
        if md_match:
            level = len(md_match.group(1))
            title = md_match.group(2)
            section_starts.append({
                'line': line_index,
                'index': current_index,
                'title': title,
                'level': level
            })

        # ALL CAPS headers (at least 3 words, all uppercase)
        elif re.match(r'^[A-Z][A-Z\s]{10,}$', trimmed) and len(trimmed.split()) >= 3:
            section_starts.append({
                'line': line_index,
                'index': current_index,
                'title': trimmed,
                'level': 1
            })

        # Numbered sections (1. Title, 1.1 Title, etc.)
        elif re.match(r'^\d+(\.\d+)*\.?\s+[A-Z]', trimmed):
            num_match = re.match(r'^(\d+(?:\.\d+)*)\.?\s+(.+)$', trimmed)
            if num_match:
                level = len(num_match.group(1).split('.'))
                title = num_match.group(2)
                section_starts.append({
                    'line': line_index,
                    'index': current_index,
                    'title': title,
                    'level': level
                })

        # Underlined headers (===== or -----)
        elif line_index < len(lines) - 1:
            next_line = lines[line_index + 1].strip()
            if re.match(r'^={3,}$', next_line):
                section_starts.append({
                    'line': line_index,
                    'index': current_index,
                    'title': trimmed,
                    'level': 1
                })
            elif re.match(r'^-{3,}$', next_line):
                section_starts.append({
                    'line': line_index,
                    'index': current_index,
                    'title': trimmed,
                    'level': 2
                })

        current_index += len(line) + 1  # +1 for newline

    # If no sections found, return entire document as one section
    if not section_starts:
        return [DocumentSection(
            id='section-0',
            title='Full Document',
            level=1,
            start_index=0,
            end_index=len(text),
            content=text
        )]

    # Create sections from detected headers
    for i, start in enumerate(section_starts):
        next_start = section_starts[i + 1] if i + 1 < len(section_starts) else None
        end_index = next_start['index'] if next_start else len(text)
        content = text[start['index']:end_index]

        sections.append(DocumentSection(
            id=f"section-{i}",
            title=start['title'],
            level=start['level'],
            start_index=start['index'],
            end_index=end_index,
            content=content
        ))

    return sections


def chunk_text(
    text: str,
    chunk_size: int = DEFAULT_CHUNK_SIZE,
    overlap: int = DEFAULT_CHUNK_OVERLAP
) -> List[Tuple[int, str]]:
    """
    Split text into overlapping chunks.

    Args:
        text: Text to chunk.
        chunk_size: Maximum characters per chunk.
        overlap: Number of overlapping characters between chunks.

    Returns:
        List of tuples (chunk_index, chunk_text).
    """
    if len(text) <= chunk_size:
        return [(0, text)]

    chunks = []
    start = 0
    chunk_index = 0

    while start < len(text):
        end = start + chunk_size
        chunk_text = text[start:end]
        chunks.append((chunk_index, chunk_text))

        # Move start forward, accounting for overlap
        start = end - overlap
        chunk_index += 1

    return chunks


def analyze_content_density(text: str) -> dict:
    """
    Analyze text to estimate content density and recommend card count.

    Args:
        text: Text to analyze.

    Returns:
        Dictionary with analysis results:
        - character_count: Total characters
        - word_count: Total words
        - recommended_cards: Suggested number of flashcards
        - density: Estimated information density
    """
    character_count = len(text)
    word_count = len(text.split())

    # Estimate: ~1 flashcard per 250-500 words
    recommended_cards = max(5, min(100, word_count // 300))

    # Density score (simplified)
    avg_word_length = character_count / max(1, word_count)
    density = "high" if avg_word_length > 6 else "medium" if avg_word_length > 4 else "low"

    return {
        "character_count": character_count,
        "word_count": word_count,
        "recommended_cards": recommended_cards,
        "density": density,
    }
