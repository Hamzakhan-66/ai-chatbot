from core.router import Router
from agents.chat_agent import ChatAgent
from agents.tool_agent import ToolAgent
from memory.conversation_memory import ConversationMemory
from memory.profile_memory import ProfileMemory
from tools.todo import TodoManager
from tools.notes import NotesManager
from tools.domain_expert import DomainExpert


class Orchestrator:

    def __init__(self, llm):

        self.router = Router()

        self.chat_agent = ChatAgent(llm)
        self.tool_agent = ToolAgent()

        self.memory = ConversationMemory()
        self.profile = ProfileMemory()

        self.todo = TodoManager()
        self.notes = NotesManager()

        self.domain = DomainExpert()

    def run(self, user_input):

        profile = self.profile.load_profile()

        action = self.router.detect(user_input)

        # =========================
        # STORY MODE
        # =========================
        if action == "story":

            story_prompt = f"""
Write a cinematic emotional story based on this input:

{user_input}

Make it immersive, dramatic, and emotional.
"""

            messages = self.memory.get()
            messages.append({
                "role": "user",
                "content": story_prompt
            })

            response = self.chat_agent.chat(messages)

            self.memory.add("user", user_input)
            self.memory.add("assistant", response)

            return response

        # =========================
        # TODO ACTIONS
        # =========================
        if action == "add_task":
            task = user_input.replace("add task", "")
            return self.todo.add_task(task.strip())

        if action == "show_tasks":
            return self.todo.show_tasks()

        # =========================
        # NOTES ACTIONS
        # =========================
        if action == "add_note":
            note = user_input.replace("add note", "")
            return self.notes.add_note(note.strip())

        if action == "show_notes":
            return self.notes.show_notes()

        # =========================
        # TOOL AGENT
        # =========================
        tool_result = self.tool_agent.execute(action, user_input)
        if tool_result:
            return tool_result

        # =========================
        # DEFAULT CHAT FLOW
        # =========================
        self.memory.add("user", user_input)

        messages = self.memory.get()

        response = self.chat_agent.chat(messages)

        self.memory.add("assistant", response)

        return response