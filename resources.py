from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Resources")
@mcp.resource("inventory://overview")
def get_inventory_overview() -> str:
    """Returns a brief overview of the inventory items available."""
    overview = """
    Inventory Overview:
    - Coffee
    - Tea
    - Sandwiches
    - Salads"""
    return overview.strip()

if __name__ == "__main__":
    mcp.run()   