"""
Anthropic Client Service

This module provides a reusable wrapper around the
Anthropic Python SDK.

All AI Agents in the application will communicate
with Claude through this client.
"""

from anthropic import Anthropic
from anthropic import APIConnectionError
from anthropic import APIStatusError
import time

from config.settings import settings
from config.logging_config import app_logger

MAX_RETRIES = 3
BASE_RETRY_DELAY = 1


class AnthropicClient:
    """Wrapper around the Anthropic SDK."""

    def __init__(self):
        self.client = None
        self.model = "claude-sonnet-4-20250514"
        # claude-sonnet-5
        # claude-haiku-4-5-20251001
        app_logger.info("Anthropic Client Created")

    def connect(self):
        app_logger.info("Connecting to Anthropic...")
        self.client = Anthropic(
            api_key=settings.anthropic_api_key, timeout=settings.anthropic_timeout
        )
        app_logger.success("Connected Successfully")

    def ask(
        self,
        prompt: str,
        system_prompt: str | None = None,
        max_tokens: int = 1000,
        temperature: float = 0.2,
    ) -> str:
        app_logger.info("Sending request to Claude...")
        if self.client is None:
            raise RuntimeError(
                "Anthropic client is not connected. Call connect() first."
            )
        # 👇 The messages.create() code goes here

        request = {
            "model": self.model,
            "max_tokens": max_tokens,
            "temperature": temperature,
            "messages": [
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
        }

        if system_prompt:
            request["system"] = system_prompt

        for attempt in range(MAX_RETRIES):
            try:
                app_logger.info(
                    f"Sending request to Claude (Attempt {attempt + 1}/{MAX_RETRIES})..."
                )

                response = self.client.messages.create(**request)

                text_parts = []

                for block in response.content:
                    if hasattr(block, "text"):
                        text_parts.append(block.text)

                app_logger.success("Claude response received")

                return "\n".join(text_parts)

            except APIConnectionError as ex:
                app_logger.warning(
                    f"Connection error (Attempt {attempt + 1}/{MAX_RETRIES}): {ex}"
                )

                if attempt < MAX_RETRIES - 1:
                    delay = BASE_RETRY_DELAY * (2**attempt)
                    app_logger.info(f"Retrying in {delay} second(s)...")
                    time.sleep(delay)
                    continue

                app_logger.error("Maximum retry attempts reached.")
                raise

            except APIStatusError as ex:
                app_logger.error(
                    f"Anthropic returned an API error "
                    f"(Status {ex.status_code}): {ex}"
                )
                raise

            except Exception as ex:
                app_logger.exception(f"Unexpected error: {ex}")
            raise
        raise RuntimeError("Unexpected execution path reached.")

        """ if system_prompt:
            request["system"] = system_prompt

        response = self.client.messages.create(**request)

        # 👇 Then we'll process the response here

        try:
            response = self.client.messages.create(**request)

            app_logger.success("Claude response received")

            text_parts = []

            for block in response.content:
                if hasattr(block, "text"):
                    text_parts.append(block.text)

            app_logger.success("Claude response received")

            return "\n".join(text_parts)

        except APIConnectionError as ex:
            app_logger.error(f"Connection error: {ex}")
            raise

        except APIStatusError as ex:
            app_logger.error(
                f"Anthropic returned an API error " f"(Status {ex.status_code}): {ex}"
            )
            raise

        except Exception as ex:
            app_logger.exception(f"Unexpected error: {ex}")
            raise """
