"""
Basic usage examples for memoreps package.

This file demonstrates how to use the memoreps library to generate
flashcards from PDFs and export them to Anki.
"""

from memoreps import FlashcardGenerator, OpenAIProvider, AnthropicProvider

# Example 1: Basic usage with OpenAI
def example_openai():
    """Generate flashcards using OpenAI GPT-4o-mini."""
    # Initialize provider with API key
    provider = OpenAIProvider(api_key="sk-your-openai-key-here")

    # Create generator
    generator = FlashcardGenerator(provider=provider)

    # Generate flashcards from PDF
    flashcards = generator.from_pdf(
        pdf_path="textbook.pdf",
        difficulty="intermediate",
        num_cards=20
    )

    # Print flashcards
    print(f"Generated {len(flashcards)} flashcards:")
    for i, card in enumerate(flashcards[:3], 1):  # Show first 3
        print(f"\nCard {i}:")
        print(f"  Q: {card.front}")
        print(f"  A: {card.back}")

    # Export to Anki
    output_path = generator.export_to_anki(
        flashcards=flashcards,
        deck_name="Biology Chapter 1",
        output_path="biology.apkg"
    )

    print(f"\n✓ Exported to {output_path}")


# Example 2: Using Anthropic Claude
def example_anthropic():
    """Generate flashcards using Anthropic Claude."""
    provider = AnthropicProvider(api_key="sk-ant-your-key-here")
    generator = FlashcardGenerator(provider=provider)

    # Generate from PDF with advanced difficulty
    flashcards = generator.from_pdf(
        pdf_path="advanced_physics.pdf",
        difficulty="advanced",
        num_cards=30
    )

    # Export
    generator.export_to_anki(
        flashcards=flashcards,
        deck_name="Advanced Physics",
        output_path="physics_advanced.apkg"
    )


# Example 3: Generate from text instead of PDF
def example_from_text():
    """Generate flashcards from raw text."""
    provider = OpenAIProvider(api_key="sk-your-key-here")
    generator = FlashcardGenerator(provider=provider)

    # Your study material as text
    text = """
    Photosynthesis is the process by which green plants convert light energy
    into chemical energy. It occurs in chloroplasts using chlorophyll.
    The process can be summarized as: 6CO2 + 6H2O + light → C6H12O6 + 6O2.

    The light-dependent reactions occur in the thylakoid membrane and produce
    ATP and NADPH. The light-independent reactions (Calvin cycle) occur in
    the stroma and use ATP and NADPH to fix carbon dioxide into glucose.
    """

    flashcards = generator.from_text(
        text=text,
        difficulty="beginner",
        num_cards=5
    )

    # Export
    generator.export_to_anki(
        flashcards=flashcards,
        deck_name="Photosynthesis Basics",
        output_path="photosynthesis.apkg"
    )


# Example 4: One-step generation and export
def example_one_step():
    """Generate and export in a single call."""
    provider = OpenAIProvider(api_key="sk-your-key-here")
    generator = FlashcardGenerator(provider=provider)

    # Generate and export in one step
    output_path = generator.generate_and_export(
        pdf_path="lecture_notes.pdf",
        deck_name="Lecture Notes - Week 1",
        output_path="lecture_week1.apkg",
        difficulty="intermediate",
        num_cards=15
    )

    print(f"Created {output_path}")


# Example 5: Error handling
def example_error_handling():
    """Demonstrate proper error handling."""
    try:
        provider = OpenAIProvider(api_key="sk-your-key")
        generator = FlashcardGenerator(provider=provider)

        flashcards = generator.from_pdf(
            pdf_path="nonexistent.pdf",
            difficulty="intermediate",
            num_cards=20
        )

    except FileNotFoundError as e:
        print(f"PDF file not found: {e}")

    except ValueError as e:
        print(f"Invalid parameter: {e}")

    except Exception as e:
        print(f"An error occurred: {e}")


if __name__ == "__main__":
    print("memoreps - Basic Usage Examples")
    print("=" * 50)
    print("\nNote: Replace API keys with your actual keys before running.")
    print("\nAvailable examples:")
    print("  1. example_openai() - Basic OpenAI usage")
    print("  2. example_anthropic() - Using Claude")
    print("  3. example_from_text() - Generate from text")
    print("  4. example_one_step() - One-step generation")
    print("  5. example_error_handling() - Error handling")

    # Uncomment to run an example:
    # example_openai()
