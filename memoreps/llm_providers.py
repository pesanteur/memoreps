"""LLM provider integrations for flashcard generation."""

from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional
import json
import time
import requests

from memoreps.config import (
    OPENAI_API_URL,
    ANTHROPIC_API_URL,
    GROQ_API_URL,
    GEMINI_API_URL,
    OPENAI_MODEL,
    ANTHROPIC_MODEL,
    GROQ_MODEL,
    GEMINI_MODEL,
    DEFAULT_MAX_RETRIES,
    DEFAULT_TIMEOUT_SECONDS,
)


class Flashcard:
    """Represents a single flashcard."""

    def __init__(self, front: str, back: str):
        """
        Initialize a flashcard.

        Args:
            front: Question or prompt on the front.
            back: Answer or explanation on the back.
        """
        self.front = front
        self.back = back

    def __repr__(self) -> str:
        return f"Flashcard(front='{self.front[:50]}...', back='{self.back[:50]}...')"

    def to_dict(self) -> Dict[str, str]:
        """Convert to dictionary."""
        return {"front": self.front, "back": self.back}


class LLMProvider(ABC):
    """Abstract base class for LLM providers."""

    def __init__(self, api_key: str):
        """
        Initialize LLM provider.

        Args:
            api_key: API key for the provider.
        """
        self.api_key = api_key

    @abstractmethod
    def generate_flashcards(
        self,
        system_prompt: str,
        user_prompt: str
    ) -> List[Flashcard]:
        """
        Generate flashcards using the LLM.

        Args:
            system_prompt: System instructions for the LLM.
            user_prompt: User prompt with content to process.

        Returns:
            List of generated flashcards.
        """
        pass

    def _retry_request(
        self,
        request_func,
        max_retries: int = DEFAULT_MAX_RETRIES
    ) -> requests.Response:
        """
        Retry HTTP request with exponential backoff.

        Args:
            request_func: Function that makes the HTTP request.
            max_retries: Maximum number of retry attempts.

        Returns:
            Response from successful request.

        Raises:
            Exception: If all retries fail.
        """
        last_exception = None

        for attempt in range(max_retries):
            try:
                response = request_func()
                response.raise_for_status()
                return response
            except requests.exceptions.RequestException as e:
                last_exception = e
                if attempt < max_retries - 1:
                    delay = (2 ** attempt) * 1  # Exponential backoff
                    time.sleep(delay)

        raise Exception(f"Request failed after {max_retries} attempts: {last_exception}")

    def _parse_flashcards(self, content: str) -> List[Flashcard]:
        """
        Parse flashcards from JSON response.

        Args:
            content: JSON string or text containing flashcard data.

        Returns:
            List of Flashcard objects.
        """
        try:
            # Try direct JSON parse
            data = json.loads(content)
            if isinstance(data, list):
                return [Flashcard(card["front"], card["back"]) for card in data]
            elif isinstance(data, dict) and "flashcards" in data:
                return [Flashcard(card["front"], card["back"]) for card in data["flashcards"]]
        except json.JSONDecodeError:
            # Try to extract JSON array from text
            import re
            match = re.search(r'\[[\s\S]*\]', content)
            if match:
                data = json.loads(match.group(0))
                return [Flashcard(card["front"], card["back"]) for card in data]

        raise Exception("Failed to parse flashcards from response")


class OpenAIProvider(LLMProvider):
    """OpenAI GPT provider."""

    def generate_flashcards(
        self,
        system_prompt: str,
        user_prompt: str
    ) -> List[Flashcard]:
        """Generate flashcards using OpenAI GPT-4o-mini."""
        def make_request():
            return requests.post(
                OPENAI_API_URL,
                headers={
                    "Content-Type": "application/json",
                    "Authorization": f"Bearer {self.api_key}",
                },
                json={
                    "model": OPENAI_MODEL,
                    "messages": [
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_prompt},
                    ],
                    "temperature": 0.7,
                    "response_format": {"type": "json_object"},
                },
                timeout=DEFAULT_TIMEOUT_SECONDS,
            )

        response = self._retry_request(make_request)
        data = response.json()
        content = data["choices"][0]["message"]["content"]
        return self._parse_flashcards(content)


class AnthropicProvider(LLMProvider):
    """Anthropic Claude provider."""

    def generate_flashcards(
        self,
        system_prompt: str,
        user_prompt: str
    ) -> List[Flashcard]:
        """Generate flashcards using Claude 3.5 Sonnet."""
        def make_request():
            return requests.post(
                ANTHROPIC_API_URL,
                headers={
                    "Content-Type": "application/json",
                    "x-api-key": self.api_key,
                    "anthropic-version": "2023-06-01",
                },
                json={
                    "model": ANTHROPIC_MODEL,
                    "max_tokens": 4096,
                    "system": system_prompt,
                    "messages": [{"role": "user", "content": user_prompt}],
                },
                timeout=90,  # Claude can be slower
            )

        response = self._retry_request(make_request)
        data = response.json()
        content = data["content"][0]["text"]
        return self._parse_flashcards(content)


class GroqProvider(LLMProvider):
    """Groq Llama provider."""

    def generate_flashcards(
        self,
        system_prompt: str,
        user_prompt: str
    ) -> List[Flashcard]:
        """Generate flashcards using Llama 3.3 70B."""
        def make_request():
            return requests.post(
                GROQ_API_URL,
                headers={
                    "Content-Type": "application/json",
                    "Authorization": f"Bearer {self.api_key}",
                },
                json={
                    "model": GROQ_MODEL,
                    "messages": [
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_prompt},
                    ],
                    "temperature": 0.7,
                },
                timeout=DEFAULT_TIMEOUT_SECONDS,
            )

        response = self._retry_request(make_request)
        data = response.json()
        content = data["choices"][0]["message"]["content"]
        return self._parse_flashcards(content)


class GeminiProvider(LLMProvider):
    """Google Gemini provider."""

    def generate_flashcards(
        self,
        system_prompt: str,
        user_prompt: str
    ) -> List[Flashcard]:
        """Generate flashcards using Gemini 1.5 Flash."""
        combined_prompt = f"{system_prompt}\n\n{user_prompt}"

        def make_request():
            return requests.post(
                f"{GEMINI_API_URL}?key={self.api_key}",
                headers={"Content-Type": "application/json"},
                json={
                    "contents": [{
                        "parts": [{"text": combined_prompt}]
                    }],
                    "generationConfig": {
                        "temperature": 0.7,
                        "topK": 40,
                        "topP": 0.95,
                        "maxOutputTokens": 8192,
                    },
                },
                timeout=DEFAULT_TIMEOUT_SECONDS,
            )

        response = self._retry_request(make_request)
        data = response.json()
        content = data["candidates"][0]["content"]["parts"][0]["text"]
        return self._parse_flashcards(content)
