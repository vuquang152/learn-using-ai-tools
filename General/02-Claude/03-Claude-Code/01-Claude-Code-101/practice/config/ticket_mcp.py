"""Read-only ticket lookup for the Claude Code 101 lab."""

from mcp.server.fastmcp import FastMCP


server = FastMCP("ticket-lab")
TICKETS = {
    "T-01": "Muốn hoàn phí",
    "T-02": "Lỗi khi tải PDF",
}


@server.tool()
def get_ticket(ticket_id: str) -> str:
    """Look up a sample ticket by ID."""
    if ticket_id not in TICKETS:
        raise ValueError(f"ticket_not_found: {ticket_id}")
    return TICKETS[ticket_id]


if __name__ == "__main__":
    server.run(transport="stdio")
