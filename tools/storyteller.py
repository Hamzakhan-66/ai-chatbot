class StoryTeller:

    def build_prompt(self, topic):

        return f"""
        Write a cinematic emotional story about:
        {topic}

        Make it immersive and dramatic.
        """