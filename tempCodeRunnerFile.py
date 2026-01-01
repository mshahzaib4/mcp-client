load_dotenv()
chat_model = ChatGoogleGenerativeAI(
    model="gemini-flash-lite-latest",   
    temperature=0
)

servers = {
    "math":{
        "transport": "stadio",
        "command": r"C:\Users\shahz\miniconda3\envs\machine_learning\Scripts\uv.exe",
            "args": [
            "run",
            "fastmcp",
            "run",
            r"D:\Code\MCP Server\mcp-client\main.py "

        ]
    }
}
async def main():
    print("Starting MCP Client...")
    client = MultiServerMCPClient()
    tools = await client.connect()
    print("")
    named_tools = {}
    for tool in tools:
        named_tools[tool.name] = tool

    llm_with_tools = chat_model.bind_tools(named_tools)
    prompt = "what is the product of 15 and 23?"
    response = await llm_with_tools.invoke(prompt)
    print("Response:")
    print(response)

if __name__ == "__main__":
    asyncio.run(main())