'''
resources/read
        ↓
Resource Registry
        ↓
Resource Function
        ↓
Storage
        ↓
notes.json
'''

from storage import NoteStorage


storage = NoteStorage("notes.json")

def read_all_notes():

    notes = storage.list_notes()

    return [
        note.model_dump(mode="json")
        for note in notes
    ]

def read_note(note_id: str):

    note = storage.get_note(note_id)

    if note is None:
        raise ValueError(
            f"Note not found: {note_id}"
        )

    return note.model_dump(mode="json")

