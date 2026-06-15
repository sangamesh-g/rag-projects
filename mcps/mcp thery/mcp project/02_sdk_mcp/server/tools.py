from storage import NoteStorage


storage = NoteStorage("notes.json")

# Why not call storage directly?

# The answer becomes clear when we start adding:
    # parameter validation
    # permissions
    # logging
    # audit trails
    # metrics
    # caching
    # MCP response formatting

def create_note(
    title: str,
    content: str
) -> dict:

    note = storage.create_note(
        title=title,
        content=content
    )

    return note.model_dump(mode="json")


def get_note(
    note_id: str
) -> dict:

    note = storage.get_note(note_id)

    if note is None:
        raise ValueError(
            f"Note '{note_id}' not found"
        )

    return note.model_dump(mode="json")


def list_notes() -> dict[str, list[dict]]:

    notes = storage.list_notes()

    return {
        "notes": [
            note.model_dump(mode="json")
            for note in notes
        ]
    }


def update_note(
    note_id: str,
    title: str | None = None,
    content: str | None = None
) -> dict:

    note = storage.update_note(
        note_id=note_id,
        title=title,
        content=content
    )

    if note is None:
        raise ValueError(
            f"Note '{note_id}' not found"
        )

    return note.model_dump(mode="json")


def delete_note(
    note_id: str
) -> dict:

    deleted = storage.delete_note(note_id)

    if not deleted:
        raise ValueError(
            f"Note '{note_id}' not found"
        )

    return {
        "success": True,
        "deleted_note_id": note_id
    }


def search_notes(
    query: str
) -> dict[str, list[dict]]:

    notes = storage.search_notes(query)

    return {
        "notes": [
            note.model_dump(mode="json")
            for note in notes
        ]
    }