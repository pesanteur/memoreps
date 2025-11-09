"""Anki .apkg file export functionality."""

from typing import List
import genanki
import random

from memoreps.llm_providers import Flashcard
from memoreps.config import DEFAULT_DECK_NAME


class AnkiExporter:
    """Export flashcards to Anki .apkg format."""

    def __init__(self):
        """Initialize Anki exporter."""
        # Create a basic Anki model
        self.model = genanki.Model(
            random.randrange(1 << 30, 1 << 31),
            'Basic (memoreps)',
            fields=[
                {'name': 'Front'},
                {'name': 'Back'},
            ],
            templates=[
                {
                    'name': 'Card 1',
                    'qfmt': '{{Front}}',
                    'afmt': '{{FrontSide}}<hr id="answer">{{Back}}',
                },
            ],
            css='.card { font-family: arial; font-size: 20px; text-align: center; color: black; background-color: white; }'
        )

    def export(
        self,
        flashcards: List[Flashcard],
        deck_name: str = DEFAULT_DECK_NAME,
        output_path: str = "deck.apkg"
    ) -> str:
        """
        Export flashcards to Anki .apkg file.

        Args:
            flashcards: List of Flashcard objects to export.
            deck_name: Name for the Anki deck.
            output_path: Path where .apkg file will be saved.

        Returns:
            Path to the created .apkg file.

        Raises:
            Exception: If export fails.
        """
        try:
            # Create deck with random ID
            deck = genanki.Deck(
                random.randrange(1 << 30, 1 << 31),
                deck_name
            )

            # Add notes (flashcards) to deck
            for flashcard in flashcards:
                note = genanki.Note(
                    model=self.model,
                    fields=[flashcard.front, flashcard.back]
                )
                deck.add_note(note)

            # Create package and write to file
            package = genanki.Package(deck)
            package.write_to_file(output_path)

            return output_path

        except Exception as e:
            raise Exception(f"Failed to export to Anki format: {str(e)}")

    @staticmethod
    def export_to_file(
        flashcards: List[Flashcard],
        deck_name: str,
        output_path: str
    ) -> str:
        """
        Convenience static method for quick exports.

        Args:
            flashcards: List of flashcards to export.
            deck_name: Name for the deck.
            output_path: Output file path.

        Returns:
            Path to created file.
        """
        exporter = AnkiExporter()
        return exporter.export(flashcards, deck_name, output_path)
