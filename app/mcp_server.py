from mcp.server.fastmcp import FastMCP
from app.tools import summarize_numbers

mcp = FastMCP("agentic-ai-platform")

@mcp.tool()
def numeric_summary(values: list[float]) -> dict:
    """Calculate descriptive statistics for supplied numeric values."""
    return summarize_numbers(values)

if __name__ == "__main__":
    mcp.run(transport="stdio")
