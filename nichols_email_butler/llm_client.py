from openai import OpenAI

from nichols_email_butler.config import Config


class LLMClient:
    def __init__(
        self,
        config: Config
    ):
        self.model = config["llm.model"]
        self.client = OpenAI(base_url=config["llm.base_url"], api_key="lm-studio")

    def create(self, prompt: str) -> str:
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
        )
        return response.choices[0].message.content