class ChatAgent:

    def __init__(self, llm):

        self.llm = llm

    def chat(self, messages):

        return self.llm.generate([
            {
                "role": "system",
                "content": "You are a helpful assistant."
            },

            *messages
        ])