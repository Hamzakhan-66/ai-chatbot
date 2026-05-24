from storage.storage import Storage


class TodoManager:

    def __init__(self):

        self.db = Storage("storage/data/tasks.json")

    def add_task(self, task):

        tasks = self.db.read()

        tasks.append({
            "task": task
        })

        self.db.write(tasks)
        return f"Task added: {task}"

    def show_tasks(self):

        tasks = self.db.read()

        if not tasks:
            return "No tasks available"

        output = []

        for i, task in enumerate(tasks, start=1):
            output.append(f"{i}. {task['task']}")

        return "\n".join(output)