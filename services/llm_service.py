import json
import os
import time
from typing import Any

import requests

try:
    from dotenv import load_dotenv
except ImportError:  # pragma: no cover
    load_dotenv = None


class NvidiaMistralClient:
    """Client for NVIDIA Mistral LLM via the NVIDIA API."""

    ENDPOINT = "https://integrate.api.nvidia.com/v1/chat/completions"
    MODEL = "mistralai/mistral-large-3-675b-instruct-2512"

    def __init__(self, api_key: str | None = None) -> None:
        if load_dotenv is not None:
            load_dotenv()
        self.api_key = api_key or os.getenv("NVIDIA_API_KEY")
        if not self.api_key:
            raise EnvironmentError("NVIDIA_API_KEY environment variable is required. Set NVIDIA_API_KEY in your shell or in a local .env file.")

    def generate(self, prompt: str) -> str:
        payload: dict[str, Any] = {
            "model": self.MODEL,
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0.15,
            "max_tokens": 2048,
        }
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {self.api_key}",
        }

        max_retries = 3
        last_error: Exception | None = None
        for attempt in range(1, max_retries + 1):
            try:
                response = requests.post(self.ENDPOINT, json=payload, headers=headers, timeout=120)
                if response.status_code != 200:
                    raise RuntimeError(
                        f"LLM request failed with status {response.status_code}: {response.text}"
                    )
                break  # success
            except (requests.exceptions.Timeout, requests.exceptions.ConnectionError) as exc:
                last_error = exc
                if attempt < max_retries:
                    time.sleep(2 ** attempt)  # exponential backoff: 2s, 4s
                    continue
                raise RuntimeError(
                    f"LLM request failed after {max_retries} attempts: {last_error}"
                ) from last_error

        result = response.json()
        choices = result.get("choices")
        if not choices or not isinstance(choices, list):
            raise ValueError("Invalid LLM response format: missing choices.")

        message = choices[0].get("message", {}).get("content", "")
        if not isinstance(message, str) or not message.strip():
            raise ValueError("LLM returned an empty response.")

        return message.strip()
