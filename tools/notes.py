from storage.storage import Storage


class NotesManager:

    def __init__(self):

        self.db = Storage("storage/data/notes.json")

    def add_note(self, note):

        notes = self.db.read()

        notes.append({
            "note": note
        })

        self.db.write(notes)

        return "Note saved successfully"

    def show_notes(self):

        notes = self.db.read()

        if not notes:
            return "No notes found"

        output = []

        for i, note in enumerate(notes, start=1):
            output.append(f"{i}. {note['note']}")

        return "\n".join(output)