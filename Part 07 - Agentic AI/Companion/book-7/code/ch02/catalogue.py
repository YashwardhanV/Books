from mcp.server.fastmcp import FastMCP
from pydantic import BaseModel, Field

api = FastMCP("Reading room", log_level="ERROR")
KEY = "book://notes/c7"
TEXT = "A checkpoint records completed work."


class Hit(BaseModel):
    uri: str
    quote: str


@api.tool()
def find_note(
    query: str = Field(min_length=1, max_length=60),
) -> Hit:
    """Look up one phrase in the public demo notes."""
    term = query.strip().casefold()
    if not term or term not in TEXT.casefold():
        raise ValueError("No matching note")
    return Hit(uri=KEY, quote=TEXT)


@api.resource(KEY)
def chapter() -> str:
    return TEXT


@api.prompt()
def explain() -> str:
    return "Explain the note and cite its URI."


if __name__ == "__main__":
    api.run(transport="stdio")
