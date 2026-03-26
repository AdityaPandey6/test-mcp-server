from fastmcp import FastMCP
import random
import json

mcp = FastMCP("Simple Calculator")

@mcp.tool
def add(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b

@mcp.tool
def subtract(a: int, b: int) -> int:
    """Subtract two numbers."""
    return a - b

@mcp.tool
def generate_random_numbers(n: int, lower: int, upper: int) -> list:
    """Generate a list of n random numbers between lower and upper."""
    return [random.randint(lower, upper) for _ in range(n)]

if __name__ == "__main__":
    mcp.run(transport="http" , host="0.0.0.0", port=8000)
