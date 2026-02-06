import logging
import httpx
from app.core.config import settings
import asyncio

logger = logging.getLogger("rag.llm")


class AzureDeepSeekClient:
    def __init__(self):
        self.endpoint = settings.AZURE_DEEPSEEK_ENDPOINT.rstrip("/")
        self.api_key = settings.AZURE_DEEPSEEK_API_KEY
        self.deployment = settings.AZURE_DEEPSEEK_DEPLOYMENT
        self.timeout = settings.LLM_TIMEOUT

        if not all([self.endpoint, self.api_key, self.deployment]):
            raise RuntimeError("Azure DeepSeek configuration incomplete")

        self.url = (
            f"{self.endpoint}/models/chat/completions"
            "?api-version=2024-05-01-preview"
        )

        self.headers = {
            "Content-Type": "application/json",
            "api-key": self.api_key,
        }

    async def chat(self, system_prompt: str, user_prompt: str) -> str:
        payload = {
            "model": self.deployment,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            "temperature": 0.0,
        }

        for attempt in range(1, settings.LLM_MAX_RETRIES + 1):
            try:
                logger.info(f"LLM request attempt {attempt}")

                async with httpx.AsyncClient(timeout=self.timeout) as client:
                    response = await client.post(
                        self.url,
                        headers=self.headers,
                        json=payload,
                    )

                if response.status_code == 200:
                    data = response.json()
                    return data["choices"][0]["message"]["content"]

                if response.status_code in {429, 500, 502, 503, 504}:
                    logger.warning(
                        f"Retryable LLM error {response.status_code}: {response.text}"
                    )
                else:
                    # Non-retryable
                    logger.error(
                        f"Non-retryable LLM error {response.status_code}: {response.text}"
                    )
                    raise RuntimeError("LLM request failed")

            except (httpx.TimeoutException, httpx.NetworkError) as e:
                logger.warning(f"LLM network/timeout error: {e}")

            # Backoff before retry (except last attempt)
            if attempt < settings.LLM_MAX_RETRIES:
                sleep_time = settings.LLM_RETRY_BACKOFF ** attempt
                logger.info(f"Retrying in {sleep_time:.1f}s")
                await asyncio.sleep(sleep_time)

        logger.error("LLM request failed after max retries")
        raise RuntimeError("LLM request failed after retries")
