
from database import get_connection


def book_item(trip_id, item_id, item_type):
    connection = get_connection()

    try:
        cursor = connection.cursor()

        # Prevent simultaneous duplicate booking requests
        cursor.execute("BEGIN IMMEDIATE")

        # Check whether trip exists
        cursor.execute(
            "SELECT id FROM trips WHERE id = ?",
            (trip_id,)
        )

        trip = cursor.fetchone()

        if trip is None:
            connection.rollback()
            return {"error": "Trip not found"}

        # Check for an existing active booking
        cursor.execute(
            """
            SELECT id, status
            FROM bookings
            WHERE trip_id = ?
            AND item_id = ?
            AND item_type = ?
            AND status = 'confirmed'
            LIMIT 1
            """,
            (trip_id, item_id, item_type)
        )

        existing_booking = cursor.fetchone()

        if existing_booking:
            connection.commit()

            return {
                "message": "This item is already booked!",
                "booking_id": existing_booking[0],
                "trip_id": trip_id,
                "item_id": item_id,
                "item_type": item_type,
                "status": existing_booking[1],
                "already_booked": True
            }

        # Create booking only if no confirmed duplicate exists
        cursor.execute(
            """
            INSERT INTO bookings
            (trip_id, item_id, item_type, status)
            VALUES (?, ?, ?, ?)
            """,
            (trip_id, item_id, item_type, "confirmed")
        )

        booking_id = cursor.lastrowid

        connection.commit()

        return {
            "message": "Booking created successfully!",
            "booking_id": booking_id,
            "trip_id": trip_id,
            "item_id": item_id,
            "item_type": item_type,
            "status": "confirmed",
            "already_booked": False
        }

    except Exception as e:
        connection.rollback()
        return {"error": str(e)}

    finally:
        connection.close()


def change_booking(booking_id, new_item_id, new_item_type):
    connection = get_connection()

    try:
        cursor = connection.cursor()
        cursor.execute("BEGIN IMMEDIATE")

        cursor.execute(
            """
            SELECT id, trip_id, status
            FROM bookings
            WHERE id = ?
            """,
            (booking_id,)
        )

        booking = cursor.fetchone()

        if booking is None:
            connection.rollback()
            return {"error": "Booking not found"}

        trip_id = booking[1]
        status = booking[2]

        if status == "cancelled":
            connection.rollback()
            return {"error": "Cannot modify a cancelled booking"}

        # Prevent changing to an item already booked
        cursor.execute(
            """
            SELECT id
            FROM bookings
            WHERE trip_id = ?
            AND item_id = ?
            AND item_type = ?
            AND status = 'confirmed'
            AND id != ?
            LIMIT 1
            """,
            (trip_id, new_item_id, new_item_type, booking_id)
        )

        duplicate = cursor.fetchone()

        if duplicate:
            connection.rollback()
            return {
                "error": "This item is already booked for this trip",
                "existing_booking_id": duplicate[0]
            }

        cursor.execute(
            """
            UPDATE bookings
            SET item_id = ?, item_type = ?
            WHERE id = ?
            """,
            (new_item_id, new_item_type, booking_id)
        )

        connection.commit()

        return {
            "message": "Booking updated successfully!",
            "booking_id": booking_id,
            "new_item_id": new_item_id,
            "new_item_type": new_item_type,
            "status": "confirmed"
        }

    except Exception as e:
        connection.rollback()
        return {"error": str(e)}

    finally:
        connection.close()


def cancel_booking(booking_id):
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            "SELECT id, status FROM bookings WHERE id = ?",
            (booking_id,)
        )

        booking = cursor.fetchone()

        if booking is None:
            return {"error": "Booking not found"}

        if booking[1] == "cancelled":
            return {
                "message": "Booking is already cancelled",
                "booking_id": booking_id,
                "status": "cancelled"
            }

        cursor.execute(
            """
            UPDATE bookings
            SET status = ?
            WHERE id = ?
            """,
            ("cancelled", booking_id)
        )

        connection.commit()

        return {
            "message": "Booking cancelled successfully!",
            "booking_id": booking_id,
            "status": "cancelled"
        }

    except Exception as e:
        connection.rollback()
        return {"error": str(e)}

    finally:
        connection.close()
