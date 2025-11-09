"""Configuration and constants for memoreps package."""

from typing import Dict, List

# API Endpoints
OPENAI_API_URL = "https://api.openai.com/v1/chat/completions"
ANTHROPIC_API_URL = "https://api.anthropic.com/v1/messages"
GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"
GEMINI_API_URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent"

# Model Names
OPENAI_MODEL = "gpt-4o-mini"
ANTHROPIC_MODEL = "claude-3-5-sonnet-20241022"
GROQ_MODEL = "llama-3.3-70b-versatile"
GEMINI_MODEL = "gemini-1.5-flash"

# Difficulty Levels
DIFFICULTY_LEVELS: Dict[str, str] = {
    "beginner": (
        "Focus on fundamental concepts, definitions, and basic facts. "
        "Use simple, clear language. Questions should test basic recall and recognition."
    ),
    "intermediate": (
        "Balance between recall and understanding. Include some analysis and application questions. "
        "Assume basic familiarity with the topic."
    ),
    "advanced": (
        "Focus on complex concepts, relationships, and applications. "
        "Include synthesis and evaluation questions. Assume strong background knowledge."
    ),
}

# Flashcard Generation Prompts
SYSTEM_PROMPT_TEMPLATE = """You are an expert at creating high-quality flashcards optimized for active recall and spaced repetition learning.

DIFFICULTY LEVEL: {difficulty_level}
{difficulty_guidance}

FLASHCARD PRINCIPLES:
1. One concept per card - Break complex ideas into multiple simple cards
2. Clear, specific questions - Avoid vague or overly broad prompts
3. Complete, accurate answers - Provide sufficient context without being verbose
4. Test understanding, not just memorization - Focus on "why" and "how" questions when appropriate
5. Use precise language - No ambiguous terms or unclear references

QUESTION TYPES TO INCLUDE:
- Definitions: "What is [concept]?"
- Relationships: "How does X relate to Y?"
- Applications: "When would you use [concept]?"
- Comparisons: "What's the difference between X and Y?"
- Explanations: "Why does [phenomenon] occur?"
- Examples: "What is an example of [concept]?"

FORMATTING GUIDELINES:
- Front: Should be a clear, direct question or prompt
- Back: Should be concise but complete - 1-3 sentences ideal
- Use bullet points in answers when listing multiple items
- Include relevant examples in answers when helpful

AVOID:
- Yes/no questions without follow-up
- Overly complex multi-part questions
- Questions requiring long lists to be memorized
- Redundant or overlapping questions
- Trivial details not essential to understanding

Return ONLY a JSON array with this exact format:
[{{"front": "Question?", "back": "Answer"}}]"""

USER_PROMPT_TEMPLATE = """Create {num_cards} high-quality flashcards from the following educational content. Focus on the most important concepts, principles, and relationships. Ensure each card tests a single, specific piece of knowledge:

{text}"""

# Retry Configuration
DEFAULT_MAX_RETRIES = 3
DEFAULT_TIMEOUT_SECONDS = 60
DEFAULT_RETRY_DELAY_MS = 1000
DEFAULT_MAX_DELAY_MS = 10000

# Text Processing
DEFAULT_CHUNK_SIZE = 50000  # characters
DEFAULT_CHUNK_OVERLAP = 500  # characters
MIN_SECTION_LENGTH = 100  # minimum characters for a section

# Defaults
DEFAULT_NUM_CARDS = 20
DEFAULT_DIFFICULTY = "intermediate"
DEFAULT_DECK_NAME = "Imported Deck"
