from mcp import types


async def list_prompts():

    return [
        types.Prompt(
            name="summarize_notes",
            description="Summarize all notes",
            arguments=[]
        ),
        types.Prompt(
            name="study_notes",
            description="Create study material from notes",
            arguments=[
                types.PromptArgument(
                    name="topic",
                    description="Topic to study",
                    required=True
                )
            ]
        ),
        types.Prompt(
            name="daily_review",
            description="Review today's notes",
            arguments=[]
        )
    ]


async def get_prompt(name: str, arguments: dict | None = None):

    arguments = arguments or {}

    if name == "summarize_notes":

        return types.GetPromptResult(
            description="Summarize notes",
            messages=[
                types.PromptMessage(
                    role="user",
                    content=types.TextContent(
                        type="text",
                        text="""
Summarize all available notes.

Focus on:
- Main ideas
- Important facts
- Action items

answer in only 3 bullet points.
"""
                    )
                )
            ]
        )

    if name == "study_notes":

        topic = arguments.get("topic", "all notes")

        return types.GetPromptResult(
            description="Study notes prompt",
            messages=[
                types.PromptMessage(
                    role="user",
                    content=types.TextContent(
                        type="text",
                        text=f"""
Create study material from {topic}.

Include:
- Key concepts
- Quiz questions
- Important definitions
- Summary
"""
                    )
                )
            ]
        )

    if name == "daily_review":

        return types.GetPromptResult(
            description="Daily review prompt",
            messages=[
                types.PromptMessage(
                    role="user",
                    content=types.TextContent(
                        type="text",
                        text="""
Review today's notes.

Provide:
- What was learned
- Open questions
- Topics requiring revision
"""
                    )
                )
            ]
        )

    raise ValueError(f"Unknown prompt: {name}")