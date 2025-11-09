"""
memoreps - Convert PDFs to Anki flashcards using AI.

A Python package for generating high-quality flashcards from PDF documents
using various LLM providers (OpenAI, Anthropic, Groq, Gemini).
"""

__version__ = "0.1.0"
__author__ = "Anki Flashcard App"
__license__ = "MIT"

from memoreps.flashcard_generator import FlashcardGenerator
from memoreps.llm_providers import (
    LLMProvider,
    OpenAIProvider,
    AnthropicProvider,
    GroqProvider,
    GeminiProvider,
)
from memoreps.pdf_processor import PDFProcessor
from memoreps.anki_exporter import AnkiExporter

__all__ = [
    "FlashcardGenerator",
    "LLMProvider",
    "OpenAIProvider",
    "AnthropicProvider",
    "GroqProvider",
    "GeminiProvider",
    "PDFProcessor",
    "AnkiExporter",
]
