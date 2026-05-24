from tools.calculator import Calculator
from tools.storyteller import StoryTeller


class ToolAgent:

    def __init__(self):

        self.calculator = Calculator()
        self.story = StoryTeller()

    def execute(self, action, text):

        if action == "calculate":
            return self.calculator.calculate(text)

        if action == "story":
            return self.story.build_prompt(text)

        return None