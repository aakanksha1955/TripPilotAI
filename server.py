
from mcp.server.fastmcp import FastMCP

from tools.flights import search_flights
from tools.hotels import search_stays
from tools.activities import search_activities as search_activities_data
from tools.trips import create_trip, get_trip_summary
from tools.bookings import book_item, change_booking, cancel_booking


mcp = FastMCP("TripPilot AI")


@mcp.tool()
def search_flights_tool(from_city: str, to_city: str):
    """Search available flights between two cities."""
    return search_flights(from_city, to_city)


@mcp.tool()
def search_stays_tool(city: str, max_price: float):
    """Search available hotels within a nightly budget."""
    return search_stays(city, max_price)


@mcp.tool()
def search_activities_tool(city: str, category: str):
    """Search activities by city and category."""
    result = search_activities_data(city, category)
    print("ACTIVITY SEARCH RESULT:", result)
    return result


@mcp.tool()
def create_trip_tool(destination: str, start_date: str, end_date: str, budget: float):
    """Create a new travel trip."""
    return create_trip(destination, start_date, end_date, budget)


@mcp.tool()
def book_item_tool(trip_id: int, item_id: str, item_type: str):
    """Create a simulated travel booking."""
    return book_item(trip_id, item_id, item_type)


@mcp.tool()
def change_booking_tool(booking_id: int, new_item_id: str, new_item_type: str):
    """Change an existing booking."""
    return change_booking(booking_id, new_item_id, new_item_type)


@mcp.tool()
def cancel_booking_tool(booking_id: int):
    """Cancel an existing booking."""
    return cancel_booking(booking_id)


@mcp.tool()
def get_trip_summary_tool(trip_id: int):
    """Get complete trip and booking details."""
    return get_trip_summary(trip_id)


if __name__ == "__main__":
    mcp.run()
