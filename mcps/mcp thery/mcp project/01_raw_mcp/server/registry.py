from tools import (
    create_note,
    get_note,
    list_notes,
    update_note,
    delete_note,
    search_notes
)


class ToolRegistry:

    def __init__(self):

        self.tools = {
            "create_note": create_note,
            "get_note": get_note,
            "list_notes": list_notes,
            "update_note": update_note,
            "delete_note": delete_note,
            "search_notes": search_notes,
        }

    def list_tools(self):
        return list(self.tools.keys())
    
    def get_tool(self, name: str):

        tool = self.tools.get(name)

        if tool is None:
            raise ValueError(
                f"Unknown tool: {name}"
            )

        return tool
    
    def execute(
        self,
        name: str,
        arguments: dict
    ):
        tool = self.get_tool(name)

        return tool(**arguments)
    
registry = ToolRegistry()

# print("Available tools:", registry.list_tools())
# print(registry.execute(
#     "create_note",
#     {
#         "title": "My Note",
#         "content": "This is the content of my note."
#     }
# ))

# print("create_note tool executed successfully.")

# print(registry.execute(
#     "delete_note",
#     {
#         "note_id": "64df0ca2-3621-499b-a42a-6ed0a66eacca"
#     }

# ))

# print("delete_note tool executed successfully.")