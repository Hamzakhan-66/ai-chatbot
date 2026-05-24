from core.router import Router
from agents.chat_agent import ChatAgent
from core.client import LLMClient

from tools.todo import TodoManager
from tools.notes import NotesManager
from agents.story_agent import StoryAgent


class App:

    def __init__(self):

        # CORE
        self.router = Router()
        self.llm = LLMClient()
        self.ai = ChatAgent(self.llm)

        # TOOLS
        self.todo = TodoManager()
        self.notes = NotesManager()
        self.story = StoryAgent()

        # MEMORY
        self.history = []

    def run(self, user_input):

        action = self.router.detect(user_input)

        # =========================================
        # TODO MANAGER
        # =========================================

        if action == "add_task":

            task = (
                user_input.lower()
                .replace("add task", "")
                .strip()
            )

            return self.todo.add_task(task)

        if action == "show_tasks":

            return self.todo.show_tasks()

        # =========================================
        # NOTES SYSTEM
        # =========================================

        if action == "add_note":

            note = (
                user_input.lower()
                .replace("add note", "")
                .strip()
            )

            return self.notes.add_note(note)

        if action == "show_notes":

            return self.notes.show_notes()

        if action == "summary_notes":

            return self.notes.summarize_notes()

        # =========================================
        # STORY GENERATOR
        # =========================================

        # STORY GENERATOR

        if action == "story":

            print("DEBUG: STORY MODE DETECTED")

            prompt = self.story.build_prompt(user_input)

            print(prompt)

            response = self.ai.chat([
                {
                    "role": "user",
                    "content": prompt
                }
            ])

            print("DEBUG RESPONSE:", response)

            return response

        # =========================================
        # NORMAL CHAT MODE
        # =========================================

        self.history.append({
            "role": "user",
            "content": user_input
        })

        response = self.ai.chat(self.history)

        self.history.append({
            "role": "assistant",
            "content": response
        })

        return response


# =========================================
# RUN APPLICATION
# =========================================

if __name__ == "__main__":

    app = App()

    print("\n🤖 Advanced AI Assistant Started")
    print("Type 'exit' to quit\n")

    while True:

        msg = input("You: ")

        if msg.lower() == "exit":

            print("\nBot: Goodbye 👋\n")
            break

        try:

            result = app.run(msg)

            print(f"\nBot: {result}\n")

        except Exception as e:

            print(f"\nError: {e}\n")