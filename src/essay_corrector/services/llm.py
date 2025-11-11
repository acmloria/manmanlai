from abc import ABC, abstractmethod
import httpx
from openai import OpenAI
from ..openai_config import settings
from ..logging_setup import get_logger

logger = get_logger(__name__)

class LLMClient(ABC):
    @abstractmethod
    def correct(self, system_prompt: str, user_prompt: str) -> str: ...

class OpenAILLM(LLMClient):
    def __init__(self, api_key: str | None = None, model: str | None = None, temperature: float | None = None):
        key = api_key or settings.openai_api_key
        if not key:
            raise RuntimeError("OPENAI_API_KEY not set.")
        # Build own httpx.Client so OpenAI SDK won't pass proxies=
        http_client = httpx.Client(timeout=30.0)
        self.client = OpenAI(api_key=key, http_client=http_client)
        self.model = model or settings.model_name
        self.temperature = temperature if temperature is not None else settings.temperature

    def correct(self, system_prompt: str, user_prompt: str) -> str:
        logger.info("Calling OpenAI model=%s", self.model)
        resp = self.client.chat.completions.create(
            model=self.model,
            temperature=self.temperature,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
        )
        return resp.choices[0].message.content or ""
