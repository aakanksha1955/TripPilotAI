
import os
import uvicorn

from mcp.server.fastmcp import FastMCP
from mcp.server.transport_security import TransportSecuritySettings

from database import create_tables

from tools.flights import search_flights as flights_data
from tools.hotels import search_stays as stays_data
from tools.activities import search_activities as activities_data
from tools.trips import create_trip as create_trip_data
from tools.trips import get_trip_summary as summary_data
from tools.bookings import book_item as book_item_data
from tools.bookings import change_booking as change_booking_data
from tools.bookings import cancel_booking as cancel_booking_data


# Create database tables automatically when the server starts
create_tables()


# Configure MCP server security
mcp = FastMCP(
    "TripPilot AI",
    stateless_http=True,
    transport_security=TransportSecuritySettings(
        allowed_hosts=[
            "trippilotai-zf6d.onrender.com",
            "trippilotai-zf6d.onrender.com:*"
        ],
        allowed_origins=[
            "https://trippilotai-zf6d.onrender.com",
            "http://localhost:6274",
            "http://127.0.0.1:6274"
        ]
    )
)


@mcp.tool()
def search_flights(from_city: str, to_city: str):
    """Search available flights between two cities."""
    return flights_data(from_city, to_city)


@mcp.tool()
def search_stays(city: str, max_price: float):
    """Search available hotels within a nightly budget."""
    return stays_data(city, max_price)


@mcp.tool()
def search_activities(city: str, category: str):
    """Search activities by city and category."""
    return activities_data(city, category)


@mcp.tool()
def create_trip(destination: str, start_date: str, end_date: str, budget: float):
    """Create a new travel trip."""
    return create_trip_data(destination, start_date, end_date, budget)


@mcp.tool()
def book_item(trip_id: int, item_id: str, item_type: str):
    """Create a simulated travel booking."""
    return book_item_data(trip_id, item_id, item_type)


@mcp.tool()
def change_booking(booking_id: int, new_item_id: str, new_item_type: str):
    """Change an existing booking."""
    return change_booking_data(booking_id, new_item_id, new_item_type)


@mcp.tool()
def cancel_booking(booking_id: int):
    """Cancel an existing booking."""
    return cancel_booking_data(booking_id)


@mcp.tool()
def get_trip_summary(trip_id: int):
    """Get complete trip and booking details."""
    return summary_data(trip_id)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))

    app = mcp.streamable_http_app()

    uvicorn.run(
        app,
        host="0.0.0.0",
        port=port
    )
