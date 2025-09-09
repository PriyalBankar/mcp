from mcp.server.fastmcp import FastMCP
import requests
mcp = FastMCP("Crypto")
import sys
print("Crypto MCP server started", file=sys.stderr)

@mcp.tool()
def get_cryptocurrency_profit(crypto: str) -> str:
    """Get the price of a cryptocurrency
    Args:
     crypto:symbol of the cyrptocurrency (e.g "bitcoin","ethereum","dogecoin")
    """
    # In a real implementation, this function would call a cryptocurrency API.
    # Here, we return a mock response for demonstration purposes.
    try:
        url = f"https://api.coingecko.com/api/v3/simple/price"
        params = {
            "ids": crypto,
            "vs_currencies": "usd"
            }
        response = requests.get(url, params=params)
        print(response)
        a=response.raise_for_status()
        print(a)
        response.raise_for_status()
        data = response.json()
        price = data.get(crypto.lower(), {}).get("usd")
        if price is not None:
            return f"The current price of {crypto} is ${price} USD"
        else:
            return f"Price for {crypto} not found."
    except Exception as e:
        return f"An error occurred while fetching the price: {str(e)}"
    
if __name__ == "__main__":
    mcp.run()
    