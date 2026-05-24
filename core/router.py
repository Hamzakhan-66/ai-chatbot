class Router:

    def detect(self, text):

        text = text.lower()

        if "add task" in text:
            return "add_task"

        if "show tasks" in text:
            return "show_tasks"

        if "add note" in text:
            return "add_note"

        if "show notes" in text:
            return "show_notes"
        if "story" in text:
            return "story"
        
        if "story" in text:
            return "story"

        if any(op in text for op in ["+", "-", "*", "/"]):
            return "calculate"

        return "chat"
    