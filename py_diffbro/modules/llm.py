"""
This module contains the functions that interact with the OpenAI API.
"""

import os
import sys

from dotenv import load_dotenv
from openai import OpenAI

# load .env file
load_dotenv()


# ------------------ helpers ------------------


def make_client() -> OpenAI:
    """Create and return an OpenAI client."""
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        sys.exit(
            """

ERORR: OpenAI API key not found. Please export your key to OPENAI_API_KEY

Example bash command:
    export OPENAI_API_KEY=<your openai apikey>
            """
        )
    return OpenAI(api_key=api_key)


# ------------------ content generators ------------------


def prompt(prompt: str, model: str = "gpt-4") -> str:
    """Send a prompt to the OpenAI API and return the response content."""
    client = make_client()

    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
    )

    return response.choices[0].message.content
