# This module detects timetable clashes.
# A clash occurs when two classes are scheduled
# in the same venue at the same time.

from db.mysql import get_db_connection


def check_venue_clashes():
    """
    Detects if two classes are scheduled in the same venue
    at the same day and time.
    """

    conn = get_db_connection()

    if conn is None:
        return {"error": "Database connection failed"}

    cursor = conn.cursor(dictionary=True)

    # Query to find clashes
    query = """
    SELECT 
        s1.day_of_the_week,
        s1.start_time,
        s1.end_time,
        s1.venue_name,
        s1.unit_code AS unit_1,
        s2.unit_code AS unit_2
    FROM scheduel_table s1
    JOIN scheduel_table s2
        ON s1.day_of_the_week = s2.day_of_the_week
        AND s1.start_time = s2.start_time
        AND s1.venue_name = s2.venue_name
        AND s1.unit_code <> s2.unit_code
    """

    cursor.execute(query)

    clashes = cursor.fetchall()

    cursor.close()
    conn.close()

    return clashes