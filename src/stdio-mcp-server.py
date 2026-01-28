from __future__ import annotations

from datetime import date, datetime
from typing import Literal

from mcp.server.fastmcp import FastMCP

# Create the MCP server (Tools/Resources/Prompts can live on one server;
# here we're focusing on "Tools")
mcp = FastMCP("flight-search")


def _parse_date(d: str) -> date:
    # Expect YYYY-MM-DD
    return datetime.strptime(d, "%Y-%m-%d").date()


@mcp.tool()
def search_flights(
    origin: str,
    destination: str,
    depart_date: str,
    cabin: Literal["economy", "premium_economy", "business", "first"] = "economy",
    max_results: int = 5,
) -> list[dict]:
    """
    Search for flights (DEMO implementation).

    Args:
      origin: IATA code like "YVR"
      destination: IATA code like "SFO"
      depart_date: YYYY-MM-DD
      cabin: travel cabin
      max_results: return up to this many options

    Returns:
      A list of flight options (simulated data).
    """
    d = _parse_date(depart_date)

    # --- Demo dataset / simulated search ---
    # In a real server you'd call an external provider API here.
    all_options = [
        {
            "carrier": "AC",
            "flight": "AC567",
            "origin": origin.upper(),
            "destination": destination.upper(),
            "depart_date": d.isoformat(),
            "depart_time": "09:10",
            "arrive_time": "11:55",
            "duration_minutes": 165,
            "cabin": cabin,
            "price": {"amount": 219.00, "currency": "CAD"},
            "stops": 0,
        },
        {
            "carrier": "WS",
            "flight": "WS321",
            "origin": origin.upper(),
            "destination": destination.upper(),
            "depart_date": d.isoformat(),
            "depart_time": "13:30",
            "arrive_time": "16:35",
            "duration_minutes": 185,
            "cabin": cabin,
            "price": {"amount": 199.00, "currency": "CAD"},
            "stops": 1,
        },
        {
            "carrier": "UA",
            "flight": "UA812",
            "origin": origin.upper(),
            "destination": destination.upper(),
            "depart_date": d.isoformat(),
            "depart_time": "18:05",
            "arrive_time": "20:50",
            "duration_minutes": 165,
            "cabin": cabin,
            "price": {"amount": 249.00, "currency": "CAD"},
            "stops": 0,
        },
    ]

    # Simple filtering: (you can expand this however you want)
    options = all_options[: max(0, min(max_results, len(all_options)))]

    return options


def main() -> None:
    # Run as an MCP stdio server (critical: don't print to stdout)
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
