# memoreps - PDF to Anki Flashcards

Convert PDF documents into high-quality Anki flashcards using AI.

## Installation

```bash
pip install memoreps
```

## Quick Start

```python
from memoreps import FlashcardGenerator, OpenAIProvider

# Initialize with your API key
provider = OpenAIProvider(api_key="sk-...")
generator = FlashcardGenerator(provider=provider)

# Generate flashcards from PDF
flashcards = generator.from_pdf(
    pdf_path="textbook.pdf",
    difficulty="intermediate",
    num_cards=20
)

# Export to Anki
generator.export_to_anki(
    flashcards=flashcards,
    deck_name="Chapter 1: Biology",
    output_path="biology.apkg"
)
```

## CLI Usage

```bash
# Generate flashcards from PDF
memoreps generate textbook.pdf \\
  --provider openai \\
  --api-key sk-... \\
  --output deck.apkg \\
  --num-cards 30 \\
  --difficulty advanced

# With config file
memoreps generate textbook.pdf --config config.yaml
```

## Supported LLM Providers

- **OpenAI** (GPT-4o-mini) - Fast, cost-effective
- **Anthropic** (Claude 3.5 Sonnet) - High quality, nuanced
- **Groq** (Llama 3.3 70B) - Fast inference
- **Gemini** (Gemini 1.5 Flash) - Google's model

## Features

- 🤖 Multiple LLM providers
- 📚 Smart PDF text extraction
- 🎯 Difficulty levels (beginner, intermediate, advanced)
- 📦 Direct Anki .apkg export
- 🔄 Retry logic with exponential backoff
- 📝 Comprehensive type hints
- ✅ PEP 8 compliant

## API Reference

### FlashcardGenerator

```python
from memoreps import FlashcardGenerator, AnthropicProvider

provider = AnthropicProvider(api_key="...")
generator = FlashcardGenerator(provider=provider)

# From PDF
flashcards = generator.from_pdf(
    pdf_path="document.pdf",
    difficulty="advanced",  # or "beginner", "intermediate"
    num_cards=25
)

# From text
flashcards = generator.from_text(
    text="Your study material...",
    difficulty="intermediate",
    num_cards=15
)

# Export
generator.export_to_anki(
    flashcards=flashcards,
    deck_name="My Deck",
    output_path="output.apkg"
)
```

### LLM Providers

```python
from memoreps import (
    OpenAIProvider,
    AnthropicProvider,
    GroqProvider,
    GeminiProvider
)

# OpenAI
provider = OpenAIProvider(api_key="sk-...")

# Anthropic
provider = AnthropicProvider(api_key="sk-ant-...")

# Groq
provider = GroqProvider(api_key="gsk_...")

# Gemini
provider = GeminiProvider(api_key="...")
```

## Configuration

Example `config.yaml`:

```yaml
provider: openai
api_key: sk-...
difficulty: intermediate
num_cards: 20
deck_name: My Study Deck
output_path: deck.apkg
```

## Development

```bash
# Clone repository
git clone https://github.com/yourusername/memoreps.git
cd memoreps

# Install in development mode
pip install -e .

# Run tests
pytest

# Run linters
black memoreps/
flake8 memoreps/
```

## Requirements

- Python 3.8+
- pdfplumber
- openai
- anthropic
- google-generativeai
- genanki
- requests

## License

MIT License

## Contributing

Contributions welcome! Please read CONTRIBUTING.md first.

## Acknowledgments

Based on the Anki Flashcard App web application.
