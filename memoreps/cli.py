"""Command-line interface for memoreps."""

import argparse
import sys
from typing import Optional

from memoreps import (
    FlashcardGenerator,
    OpenAIProvider,
    AnthropicProvider,
    GroqProvider,
    GeminiProvider,
)
from memoreps.config import DEFAULT_NUM_CARDS, DEFAULT_DIFFICULTY


def create_provider(provider_name: str, api_key: str):
    """
    Create LLM provider instance.

    Args:
        provider_name: Name of provider (openai, anthropic, groq, gemini).
        api_key: API key for the provider.

    Returns:
        Provider instance.

    Raises:
        ValueError: If provider name is invalid.
    """
    providers = {
        "openai": OpenAIProvider,
        "anthropic": AnthropicProvider,
        "groq": GroqProvider,
        "gemini": GeminiProvider,
    }

    provider_class = providers.get(provider_name.lower())
    if not provider_class:
        raise ValueError(
            f"Invalid provider '{provider_name}'. "
            f"Must be one of: {', '.join(providers.keys())}"
        )

    return provider_class(api_key=api_key)


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description="Generate Anki flashcards from PDFs using AI",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Generate flashcards with OpenAI
  memoreps generate textbook.pdf --provider openai --api-key sk-... --output deck.apkg

  # Use different difficulty and card count
  memoreps generate notes.pdf --provider anthropic --api-key sk-ant-... \\
    --difficulty advanced --num-cards 30 --deck-name "Advanced Biology"

  # Use Groq for fast generation
  memoreps generate lecture.pdf --provider groq --api-key gsk_... --output lecture.apkg
        """
    )

    subparsers = parser.add_subparsers(dest="command", help="Command to execute")

    # Generate command
    generate_parser = subparsers.add_parser(
        "generate",
        help="Generate flashcards from PDF"
    )
    generate_parser.add_argument(
        "pdf_file",
        help="Path to PDF file"
    )
    generate_parser.add_argument(
        "--provider",
        required=True,
        choices=["openai", "anthropic", "groq", "gemini"],
        help="LLM provider to use"
    )
    generate_parser.add_argument(
        "--api-key",
        required=True,
        help="API key for the provider"
    )
    generate_parser.add_argument(
        "--output",
        default="flashcards.apkg",
        help="Output .apkg file path (default: flashcards.apkg)"
    )
    generate_parser.add_argument(
        "--deck-name",
        default="Imported Deck",
        help="Name for the Anki deck (default: Imported Deck)"
    )
    generate_parser.add_argument(
        "--difficulty",
        default=DEFAULT_DIFFICULTY,
        choices=["beginner", "intermediate", "advanced"],
        help=f"Difficulty level (default: {DEFAULT_DIFFICULTY})"
    )
    generate_parser.add_argument(
        "--num-cards",
        type=int,
        default=DEFAULT_NUM_CARDS,
        help=f"Number of flashcards to generate (default: {DEFAULT_NUM_CARDS})"
    )
    generate_parser.add_argument(
        "--verbose",
        "-v",
        action="store_true",
        help="Enable verbose output"
    )

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    if args.command == "generate":
        try:
            if args.verbose:
                print(f"Provider: {args.provider}")
                print(f"PDF file: {args.pdf_file}")
                print(f"Difficulty: {args.difficulty}")
                print(f"Number of cards: {args.num_cards}")
                print()

            # Create provider
            if args.verbose:
                print(f"Initializing {args.provider} provider...")
            provider = create_provider(args.provider, args.api_key)

            # Create generator
            generator = FlashcardGenerator(provider=provider)

            # Generate flashcards
            if args.verbose:
                print(f"Extracting text from PDF...")
            flashcards = generator.from_pdf(
                pdf_path=args.pdf_file,
                difficulty=args.difficulty,
                num_cards=args.num_cards
            )

            if args.verbose:
                print(f"Generated {len(flashcards)} flashcards")
                print(f"Exporting to {args.output}...")

            # Export to Anki
            output_path = generator.export_to_anki(
                flashcards=flashcards,
                deck_name=args.deck_name,
                output_path=args.output
            )

            print(f"✓ Successfully created {output_path}")
            print(f"  Deck: {args.deck_name}")
            print(f"  Cards: {len(flashcards)}")

        except FileNotFoundError as e:
            print(f"Error: {e}", file=sys.stderr)
            sys.exit(1)
        except ValueError as e:
            print(f"Error: {e}", file=sys.stderr)
            sys.exit(1)
        except Exception as e:
            print(f"Error: {e}", file=sys.stderr)
            if args.verbose:
                import traceback
                traceback.print_exc()
            sys.exit(1)


if __name__ == "__main__":
    main()
