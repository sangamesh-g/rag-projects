def register_prompts(mcp):
    """
    Register book prompts.
    """

    @mcp.prompt()
    def reading_summary(book_title: str) -> str:
        """
        Generate a reusable reading-analysis prompt.
        """
        return f"""
Analyze the book "{book_title}" and provide:

1. A concise summary of the book.
2. The central themes and ideas.
3. Key lessons or takeaways.
4. Notable characters, concepts, or arguments.
5. Strengths of the book.
6. Potential weaknesses or criticisms.
7. Who would benefit most from reading it.
8. Three discussion questions for deeper reflection.

Structure the response with clear headings and practical insights.
""".strip()