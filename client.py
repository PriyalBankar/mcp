from mcp import ClientSession,StdioServerParameters,types
from mcp.client.stdio import stdio_client
import asyncio
import traceback
import sys

# #command and args that tells the client how to run the server
# server_parameters=StdioServerParameters(
#     command="uv",
#     args=["run","weather.py"],
# )
#----second example 
server_parameters=StdioServerParameters(
    command="npx",
    args=["-y","@openbnb/mcp-server-airbnb","--ignore-robots-txt"],
)
#after running this client.py has installed this server on computer, then launched the server on
# the computer and is able to call list tools on the server 
#define a function that will run the connection to the server

async def run():
    try:
        print("Starting client...")
        async with stdio_client(server_parameters) as (read, write):
            print('read',read)
            print('write',write)
            print("client connected ,creating session...")
            async with ClientSession(read, write) as session:
                print("Initiliazing session.")
                await session.initialize()
                print('listing tools...')
                tools=await session.list_tools()
                print(f"Available tools: {tools}")
                
                #call the get_weather tool on the server
                print()
                result=await session.call_tool("airbnb_search",arguments={"location":"New York"})
                print(f"Tool resuts: {result}")
    except Exception as e:
        print("An error occurred in the client:")
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(run())