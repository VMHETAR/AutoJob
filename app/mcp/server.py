
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Job Outreach Agent")


@mcp.tool()
def get_system_status() -> dict:
    """Check the status of the job outreach system."""

    return {
        "application": "Job Outreach Agent",
        "status": "running"
    }


if __name__ == "__main__":
    mcp.run(transport="stdio")
