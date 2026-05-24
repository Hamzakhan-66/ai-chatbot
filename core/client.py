from groq import Groq
from core.config import Config


class LLMClient:

    def __init__(self):

        self.client = Groq(
            api_key=Config.GROQ_API_KEY
        )

    def generate(self, messages):

        response = self.client.chat.completions.create(

            model=Config.MODEL,

            messages=messages
        )

        return response.choices[0].message.content