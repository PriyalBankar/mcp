from mcp.server.fastmcp import FastMCP
from openai import OpenAI
from dotenv import load_dotenv
import os
from pathlib import Path

# load_dotenv()


# PERPLEXTY_API = os.getenv("PERPLEXTY_API")
# print(PERPLEXTY_API)
# import os
# print(os.environ)

dotenv_path = Path(__file__).parent / ".env"
print(f"Loading dotenv from: {dotenv_path}")
load_dotenv(dotenv_path)
# print("All env keys currently loaded:")
# print(dict(os.environ))  # For debugging only, remove later
print("PERPLEXTY_API:", os.getenv("PERPLEXTY_API"))  # Check if the key is loaded

API_KEY = os.getenv("PERPLEXTY_API")
mcp = FastMCP("WebSearch")
@mcp.tool()
def web_search(query: str) -> str:
    """Performs a web search for a query
    Args:
        query (str): The search query."""
    message =[
        {"role": "system",
          "content": ("You are an AI assistant that searches the web and responds to questions ")},
          {"role": "user",
           "content": (query)}




    ]
    client = OpenAI(api_key=API_KEY,base_url="https://api.perplexity.ai")
    response = client.chat.completions.create(
        model="sonar-pro",
        messages=message)
    return response.choices[0].message.content

if __name__ == "__main__":
    mcp.run()