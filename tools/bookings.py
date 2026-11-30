
from database import get_connection


def book_item(trip_id, item_id, item_type):
    connection = get_connection()
    cursor = connection.cursor()

    # Check whether the trip exists
    cursor.execute(
        "SELECT id FROM trips WHERE id = ?",
        (trip_id,)
    )

    trip = cursor.fetchone()

    if trip is None:
        connection.close()
        return {"error": "Trip not found"}

    # Save the booking
    cursor.execute(
        """
        INSERT INTO bookings (trip_id, item_id, item_type, status)
        VALUES (?, ?, ?, ?)
        """,
        (trip_id, item_id, item_type, "confirmed")
    )

    booking_id = cursor.lastrowid

    connection.commit()
    connection.close()

    return {
        "message": "Booking created successfully!",
        "booking_id": booking_id,
        "trip_id": trip_id,
        "item_id": item_id,
        "item_type": item_type,
        "status": "confirmed"
    }


if __name__ == "__main__":
    result = book_item(1, "FL101", "flight")
    print(result)

def change_booking(booking_id, new_item_id, new_item_type):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT id FROM bookings WHERE id = ?",
        (booking_id,)
    )

    booking = cursor.fetchone()

    if booking is None:
        connection.close()
        return {"error": "Booking not found"}

    cursor.execute(
        """
        UPDATE bookings
        SET item_id = ?, item_type = ?
        WHERE id = ?
        """,
        (new_item_id, new_item_type, booking_id)
    )

    connection.commit()
    connection.close()

    return {
        "message": "Booking updated successfully!",
        "booking_id": booking_id,
        "new_item_id": new_item_id,
        "new_item_type": new_item_type
    }

def cancel_booking(booking_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT id FROM bookings WHERE id = ?",
        (booking_id,)
    )

    booking = cursor.fetchone()

    if booking is None:
        connection.close()
        return {"error": "Booking not found"}

    cursor.execute(
        """
        UPDATE bookings
        SET status = ?
        WHERE id = ?
        """,
        ("cancelled", booking_id)
    )

    connection.commit()
    connection.close()

    return {
        "message": "Booking cancelled successfully!",
        "booking_id": booking_id,
        "status": "cancelled"
    }
