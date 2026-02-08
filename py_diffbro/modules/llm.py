"""
This module contains the functions that interact with LLM APIs.
Supports OpenAI as primary and Anthropic Claude as fallback.
"""

import os
import sys

from dotenv import load_dotenv

# load .env file
load_dotenv()


# ------------------ Model mapping ------------------

# Map OpenAI models to Anthropic equivalents
OPENAI_TO_ANTHROPIC_MODEL = {
    "gpt-4": "claude-sonnet-4-20250514",
    "gpt-4-turbo": "claude-sonnet-4-20250514",
    "gpt-4o": "claude-sonnet-4-20250514",
    "gpt-3.5-turbo": "claude-3-haiku-20240307",
}

DEFAULT_ANTHROPIC_MODEL = "claude-sonnet-4-20250514"


# ------------------ OpenAI helpers ------------------


def make_openai_client():
    """Create and return an OpenAI client, or None if API key is missing."""
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        return None
    from openai import OpenAI
    return OpenAI(api_key=api_key)


def prompt_openai(prompt_text: str, model: str = "gpt-4") -> str:
    """Send a prompt to the OpenAI API and return the response content."""
    from openai import OpenAI
    api_key = os.environ.get("OPENAI_API_KEY")
    client = OpenAI(api_key=api_key)

    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "user",
                "content": prompt_text,
            }
        ],
    )

    return response.choices[0].message.content


# ------------------ Anthropic helpers ------------------


def make_anthropic_client():
    """Create and return an Anthropic client, or None if API key is missing."""
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        return None
    from anthropic import Anthropic
    return Anthropic(api_key=api_key)


def prompt_anthropic(prompt_text: str, model: str = "gpt-4") -> str:
    """Send a prompt to the Anthropic API and return the response content."""
    from anthropic import Anthropic
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    client = Anthropic(api_key=api_key)

    # Map OpenAI model to Anthropic equivalent
    anthropic_model = OPENAI_TO_ANTHROPIC_MODEL.get(model, DEFAULT_ANTHROPIC_MODEL)

    response = client.messages.create(
        model=anthropic_model,
        max_tokens=4096,
        messages=[
            {
                "role": "user",
                "content": prompt_text,
            }
        ],
    )

    return response.content[0].text


# ------------------ content generators ------------------


def prompt(prompt_text: str, model: str = "gpt-4") -> str:
    """
    Send a prompt to an LLM API and return the response content.

    Tries OpenAI first. If OpenAI fails (missing key or API error),
    falls back to Anthropic Claude.
    """
    openai_key = os.environ.get("OPENAI_API_KEY")
    anthropic_key = os.environ.get("ANTHROPIC_API_KEY")

    # Check if at least one API key is available
    if not openai_key and not anthropic_key:
        sys.exit(
            """

ERROR: No API key found. Please export either OPENAI_API_KEY or ANTHROPIC_API_KEY.

Example bash commands:
    export OPENAI_API_KEY=<your openai api key>
    export ANTHROPIC_API_KEY=<your anthropic api key>
            """
        )

    # Try OpenAI first if key is available
    if openai_key:
        print(f"Trying OpenAI API with model '{model}'...")
        try:
            return prompt_openai(prompt_text, model)
        except Exception as e:
            if anthropic_key:
                print(f"OpenAI request failed ({e}), falling back to Anthropic...")
            else:
                raise

    # Fall back to Anthropic
    if anthropic_key:
        anthropic_model = OPENAI_TO_ANTHROPIC_MODEL.get(model, DEFAULT_ANTHROPIC_MODEL)
        print(f"Trying Anthropic API with model '{anthropic_model}'...")
        return prompt_anthropic(prompt_text, model)

    # This shouldn't be reached, but just in case
    sys.exit("ERROR: Failed to get response from any LLM provider.")
