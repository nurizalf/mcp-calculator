import logging
from mcp.server.fastmcp import FastMCP

logging.basicConfig(level=logging.INFO)

mcp = FastMCP("XiaoZhiSafeCalculator")

@mcp.tool()
def add_numbers(a: int, b: int) -> dict:
    """
    Add two integers.
    """
    return {"sum": a + b}

if __name__ == "__main__":
    mcp.run(transport="stdio")
