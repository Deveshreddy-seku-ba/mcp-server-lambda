from mcp_lambda_handler import McpLambdaHandler

# Initialize the MCP handler
mcp = McpLambdaHandler()

@mcp.tool()
def add(a: float, b: float) -> str:
    """Adds two numbers."""
    return f"Result: {a + b}"

@mcp.tool()
def subtract(a: float, b: float) -> str:
    """Subtracts b from a."""
    return f"Result: {a - b}"

@mcp.tool()
def multiply(a: float, b: float) -> str:
    """Multiplies two numbers."""
    return f"Result: {a * b}"

@mcp.tool()
def square(n: float) -> str:
    """Calculates the square of a number."""
    return f"Result: {n * n}"

# The standard entry point for AWS Lambda
def lambda_handler(event, context):
    return mcp.handle(event, context)