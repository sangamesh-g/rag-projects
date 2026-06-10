import json
import uuid

from pathlib import Path
from datetime import datetime

from models import Note


class NoteStorage:

    def __init__(self, file_path: str):
        self.file_path = Path(file_path)

        if not self.file_path.exists():
            self.file_path.write_text("[]")

    def _load_notes(self) -> list[Note]:

        raw_data = json.loads(
            self.file_path.read_text()
        )

        return [
            Note.model_validate(item)
            for item in raw_data
        ]

    def _save_notes(
        self,
        notes: list[Note]
    ) -> None:

        payload = [
            note.model_dump(mode="json")
            for note in notes
        ]

        self.file_path.write_text(
            json.dumps(payload, indent=2)
        )

    def create_note(
        self,
        title: str,
        content: str
    ) -> Note:

        notes = self._load_notes()

        now = datetime.now()

        note = Note(
            id=str(uuid.uuid4()),
            title=title,
            content=content,
            created_at=now,
            updated_at=now
        )

        notes.append(note)

        self._save_notes(notes)

        return note

    def get_note(
        self,
        note_id: str
    ) -> Note | None:

        notes = self._load_notes()

        for note in notes:
            if note.id == note_id:
                return note

        return None

    def list_notes(self) -> list[Note]:
        return self._load_notes()

    def update_note(
        self,
        note_id: str,
        title: str | None = None,
        content: str | None = None
    ) -> Note | None:

        notes = self._load_notes()

        for note in notes:

            if note.id == note_id:

                if title is not None:
                    note.title = title

                if content is not None:
                    note.content = content

                note.updated_at = datetime.now()

                self._save_notes(notes)

                return note

        return None

    def delete_note(
        self,
        note_id: str
    ) -> bool:

        notes = self._load_notes()

        original_count = len(notes)

        notes = [
            note
            for note in notes
            if note.id != note_id
        ]

        if len(notes) == original_count:
            return False

        self._save_notes(notes)

        return True

    def search_notes(
        self,
        query: str
    ) -> list[Note]:

        notes = self._load_notes()

        query = query.lower()

        return [
            note
            for note in notes
            if query in note.title.lower()
            or query in note.content.lower()
        ]