from mcp.server.fastmcp import FastMCP
mcp = FastMCP("localNotes")

@mcp.tool()
def add_note(note: str) -> str:
    """Add a note to the local notes file.
    Args:
        content (str): The content of the note to add."""
    filename = "notes.txt"
    try:
        with open(filename, "a",encoding="utf-8") as f:
            f.write(note + "\n")

        return f"content added to {filename}"
    except Exception as e:
        return f"An error occurred while adding {filename}: {str(e)}"

@mcp.tool()
def read_notes() -> str:
    """Read and return the contents of the local user notes.txt file."""
    filename = "notes.txt"
    # notes.txt
    try:
        with open(filename ,"r",encoding="utf-8") as f:
            content = f.read()
        return content if content else "No notes found."
    except FileNotFoundError:
        return "No notes file found."
    except Exception as e:
        return f"An error occurred while reading {filename}: {str(e)}"
    
if __name__ == "__main__":
    mcp.run()   