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

class ResourceRegistry:

    def __init__(self):

        self.resources = {
            "resource://notes/all": read_all_notes
        }

    def list_resources(self):
        return list(self.resources.keys())
    
    def get_resource(
        self,
        uri: str
        ):

        resource = self.resources.get(uri)

        if resource is None:
            raise ValueError(
                f"Unknown resource: {uri}"
            )

        return resource
    
    def read(self, uri: str):

        if uri == "resource://notes/all":
            return read_all_notes()

        if uri.startswith("resource://notes/"):

            note_id = uri.removeprefix(
                "resource://notes/"
            )

            return read_note(note_id)

        raise ValueError(
            f"Unknown resource: {uri}"
        )
    
registry = ResourceRegistry()

# print(
#     registry.list_resources()
# )
# print(
#     registry.read(
#         "resource://notes/all"
#     )
# )
# print("---")
# print(
#     registry.read(
#         "resource://notes/f9dea53b-a9fc-4cf1-87a1-10e23aff753a"
#     )
# )