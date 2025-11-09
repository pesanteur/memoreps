"""Tests for flashcard_generator module."""

import pytest
from unittest.mock import Mock, patch
from memoreps.flashcard_generator import FlashcardGenerator
from memoreps.llm_providers import Flashcard, OpenAIProvider


class TestFlashcardGenerator:
    """Test FlashcardGenerator class."""

    def test_init(self):
        """Test generator initialization."""
        provider = Mock(spec=OpenAIProvider)
        generator = FlashcardGenerator(provider=provider)
        assert generator.provider == provider

    def test_from_text_invalid_difficulty(self):
        """Test that invalid difficulty raises ValueError."""
        provider = Mock(spec=OpenAIProvider)
        generator = FlashcardGenerator(provider=provider)

        with pytest.raises(ValueError) as exc_info:
            generator.from_text("test text", difficulty="invalid")

        assert "Invalid difficulty level" in str(exc_info.value)

    def test_from_text_valid_difficulty(self):
        """Test flashcard generation with valid difficulty."""
        # Mock provider
        provider = Mock(spec=OpenAIProvider)
        mock_flashcards = [
            Flashcard("Question 1", "Answer 1"),
            Flashcard("Question 2", "Answer 2"),
        ]
        provider.generate_flashcards.return_value = mock_flashcards

        generator = FlashcardGenerator(provider=provider)
        flashcards = generator.from_text(
            "Test educational content",
            difficulty="intermediate",
            num_cards=2
        )

        assert len(flashcards) == 2
        assert flashcards[0].front == "Question 1"
        assert flashcards[1].back == "Answer 2"
        provider.generate_flashcards.assert_called_once()

    @patch('memoreps.flashcard_generator.PDFProcessor')
    def test_from_pdf(self, mock_pdf_processor_class):
        """Test flashcard generation from PDF."""
        # Mock PDF processor
        mock_pdf_instance = Mock()
        mock_pdf_instance.extract_text.return_value = "PDF content"
        mock_pdf_processor_class.return_value = mock_pdf_instance

        # Mock provider
        provider = Mock(spec=OpenAIProvider)
        mock_flashcards = [Flashcard("Q1", "A1")]
        provider.generate_flashcards.return_value = mock_flashcards

        generator = FlashcardGenerator(provider=provider)
        flashcards = generator.from_pdf(
            "test.pdf",
            difficulty="beginner",
            num_cards=1
        )

        assert len(flashcards) == 1
        mock_pdf_instance.extract_text.assert_called_once_with("test.pdf")

    @patch('memoreps.flashcard_generator.AnkiExporter')
    def test_export_to_anki(self, mock_exporter_class):
        """Test Anki export."""
        mock_exporter = Mock()
        mock_exporter.export.return_value = "output.apkg"
        mock_exporter_class.return_value = mock_exporter

        provider = Mock(spec=OpenAIProvider)
        generator = FlashcardGenerator(provider=provider)

        flashcards = [Flashcard("Q", "A")]
        output = generator.export_to_anki(
            flashcards=flashcards,
            deck_name="Test Deck",
            output_path="test.apkg"
        )

        assert output == "output.apkg"
        mock_exporter.export.assert_called_once_with(
            flashcards=flashcards,
            deck_name="Test Deck",
            output_path="test.apkg"
        )


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
