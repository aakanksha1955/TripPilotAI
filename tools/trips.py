
from database import get_connection


# FEATURE 1: Create a new trip
def create_trip(destination, start_date, end_date, budget):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        INSERT INTO trips (destination, start_date, end_date, budget)
        VALUES (?, ?, ?, ?)
        """,
        (destination, start_date, end_date, budget)
    )

    trip_id = cursor.lastrowid

    connection.commit()
    connection.close()

    return {
        "message": "Trip created successfully!",
        "trip_id": trip_id
    }


# FEATURE 2: Get complete trip summary
def get_trip_summary(trip_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM trips WHERE id = ?",
        (trip_id,)
    )

    trip = cursor.fetchone()

    if trip is None:
        connection.close()
        return {"error": "Trip not found"}

    cursor.execute(
        "SELECT * FROM bookings WHERE trip_id = ?",
        (trip_id,)
    )

    bookings = cursor.fetchall()

    connection.close()

    return {
        "trip": dict(trip),
        "bookings": [dict(booking) for booking in bookings]
    }


# TEST THE FUNCTIONS
if __name__ == "__main__":
    result = get_trip_summary(1)
    print(result)
