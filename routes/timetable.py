# This file contains all API routes related to the timetable.
# It allows:
# 1. Retrieving the full timetable
# 2. Filtering timetable by day
# 3. Viewing joined timetable data (unit + venue info)
# 4. Detecting timetable clashes

from flask import Blueprint, jsonify
from db.mysql import get_db_connection
from utils.clash_detection import check_venue_clashes

# Create a Blueprint for timetable routes
# url_prefix means all routes start with /timetable
timetable_bp = Blueprint("timetable", __name__, url_prefix="/timetable")


# ---------------------------------------------------------
# GET FULL TIMETABLE
# Example: GET /timetable
# ---------------------------------------------------------
@timetable_bp.route("/", methods=["GET"])
def get_timetable():
    """
    Returns the full timetable from the scheduel_table.
    """

    # Connect to database
    conn = get_db_connection()

    if conn is None:
        return {"error": "Database connection failed"}, 500

    # Dictionary cursor returns rows as JSON-like objects
    cursor = conn.cursor(dictionary=True)

    # SQL query to fetch timetable
    cursor.execute("SELECT * FROM scheduel_table")

    timetable = cursor.fetchall()

    # Close database resources
    cursor.close()
    conn.close()

    # Return data as JSON
    return jsonify(timetable)


# ---------------------------------------------------------
# GET TIMETABLE BY DAY
# Example: GET /timetable/Monday
# ---------------------------------------------------------
@timetable_bp.route("/<day>", methods=["GET"])
def get_timetable_by_day(day):
    """
    Returns timetable entries for a specific day.
    Example: /timetable/Monday
    """

    conn = get_db_connection()

    if conn is None:
        return {"error": "Database connection failed"}, 500

    cursor = conn.cursor(dictionary=True)

    # SQL query with parameterized input
    query = "SELECT * FROM scheduel_table WHERE day_of_the_week = %s"

    cursor.execute(query, (day,))

    timetable = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify(timetable)


# ---------------------------------------------------------
# GET FULL TIMETABLE WITH JOIN
# Example: GET /timetable/full
# ---------------------------------------------------------
@timetable_bp.route("/full", methods=["GET"])
def get_full_timetable():
    """
    Returns timetable with extra information by joining:
    - scheduel_table
    - unit_details
    - venue_details
    """

    conn = get_db_connection()

    if conn is None:
        return {"error": "Database connection failed"}, 500

    cursor = conn.cursor(dictionary=True)

    # SQL JOIN query to combine data from multiple tables
    query = """
    SELECT
        s.day_of_the_week,
        s.start_time,
        s.end_time,
        u.unit_code,
        u.unit_title,
        u.lecturer_name,
        v.venue_name,
        v.capacity
    FROM scheduel_table s
    JOIN unit_details u ON s.unit_code = u.unit_code
    JOIN venue_details v ON s.venue_name = v.venue_name
    """

    cursor.execute(query)

    data = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify(data)


# ---------------------------------------------------------
# CLASH DETECTION
# Example: GET /timetable/clashes
# ---------------------------------------------------------
@timetable_bp.route("/clashes", methods=["GET"])
def get_clashes():
    """
    Detects timetable clashes where two units are
    scheduled in the same venue at the same time.
    """

    # Call clash detection service
    clashes = check_venue_clashes()

    return jsonify({"clashes": clashes})