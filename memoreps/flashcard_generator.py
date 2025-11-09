"""Main flashcard generation orchestration."""

from typing import List, Optional
from memoreps.llm_providers import LLMProvider, Flashcard
from memoreps.pdf_processor import PDFProcessor
from memoreps.anki_exporter import AnkiExporter
from memoreps.config import (
    DIFFICULTY_LEVELS,
    SYSTEM_PROMPT_TEMPLATE,
    USER_PROMPT_TEMPLATE,
    DEFAULT_NUM_CARDS,
    DEFAULT_DIFFICULTY,
    DEFAULT_DECK_NAME,
)


class FlashcardGenerator:
    """Generate flashcards from PDF or text using LLMs."""

    def __init__(self, provider: LLMProvider):
        """
        Initialize flashcard generator.

        Args:
            provider: LLM provider instance (OpenAI, Anthropic, Groq, Gemini).
        """
        self.provider = provider
        self.pdf_processor = PDFProcessor()
        self.anki_exporter = AnkiExporter()

    def from_pdf(
        self,
        pdf_path: str,
        difficulty: str = DEFAULT_DIFFICULTY,
        num_cards: int = DEFAULT_NUM_CARDS
    ) -> List[Flashcard]:
        """
        Generate flashcards from a PDF file.

        Args:
            pdf_path: Path to PDF file.
            difficulty: Difficulty level (beginner, intermediate, advanced).
            num_cards: Number of flashcards to generate.

        Returns:
            List of generated Flashcard objects.

        Raises:
            FileNotFoundError: If PDF file doesn't exist.
            Exception: If generation fails.
        """
        # Extract text from PDF
        text = self.pdf_processor.extract_text(pdf_path)

        # Generate flashcards from text
        return self.from_text(text, difficulty, num_cards)

    def from_text(
        self,
        text: str,
        difficulty: str = DEFAULT_DIFFICULTY,
        num_cards: int = DEFAULT_NUM_CARDS
    ) -> List[Flashcard]:
        """
        Generate flashcards from raw text.

        Args:
            text: Text content to generate flashcards from.
            difficulty: Difficulty level (beginner, intermediate, advanced).
            num_cards: Number of flashcards to generate.

        Returns:
            List of generated Flashcard objects.

        Raises:
            ValueError: If invalid difficulty level.
            Exception: If generation fails.
        """
        # Validate difficulty level
        if difficulty not in DIFFICULTY_LEVELS:
            raise ValueError(
                f"Invalid difficulty level '{difficulty}'. "
                f"Must be one of: {', '.join(DIFFICULTY_LEVELS.keys())}"
            )

        # Build prompts
        difficulty_guidance = DIFFICULTY_LEVELS[difficulty]
        system_prompt = SYSTEM_PROMPT_TEMPLATE.format(
            difficulty_level=difficulty.upper(),
            difficulty_guidance=difficulty_guidance
        )
        user_prompt = USER_PROMPT_TEMPLATE.format(
            num_cards=num_cards,
            text=text
        )

        # Generate flashcards using LLM
        flashcards = self.provider.generate_flashcards(
            system_prompt=system_prompt,
            user_prompt=user_prompt
        )

        return flashcards

    def export_to_anki(
        self,
        flashcards: List[Flashcard],
        deck_name: str = DEFAULT_DECK_NAME,
        output_path: str = "flashcards.apkg"
    ) -> str:
        """
        Export flashcards to Anki .apkg format.

        Args:
            flashcards: List of Flashcard objects to export.
            deck_name: Name for the Anki deck.
            output_path: Path where .apkg file will be saved.

        Returns:
            Path to the created .apkg file.

        Raises:
            Exception: If export fails.
        """
        return self.anki_exporter.export(
            flashcards=flashcards,
            deck_name=deck_name,
            output_path=output_path
        )

    def generate_and_export(
        self,
        pdf_path: str,
        deck_name: str,
        output_path: str = "flashcards.apkg",
        difficulty: str = DEFAULT_DIFFICULTY,
        num_cards: int = DEFAULT_NUM_CARDS
    ) -> str:
        """
        Convenience method: generate from PDF and export in one step.

        Args:
            pdf_path: Path to PDF file.
            deck_name: Name for the Anki deck.
            output_path: Path for output .apkg file.
            difficulty: Difficulty level.
            num_cards: Number of flashcards.

        Returns:
            Path to created .apkg file.
        """
        flashcards = self.from_pdf(pdf_path, difficulty, num_cards)
        return self.export_to_anki(flashcards, deck_name, output_path)
