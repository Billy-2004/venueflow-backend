# This file contains API routes related to venues (halls).

from flask import Blueprint, jsonify
from db.mysql import get_db_connection

# Blueprint helps organize routes into modules
halls_bp = Blueprint("halls", __name__, url_prefix="/halls")


@halls_bp.route("/", methods=["GET"])
def get_halls():
    """
    Returns a list of all halls/venues from the database.
    """

    # Get database connection from db/mysql.py
    conn = get_db_connection()

    # If connection fails return error response
    if conn is None:
        return {"error": "Database connection failed"}, 500

    # Create cursor that returns results as dictionaries instead of tuples for easier JSON conversion
    cursor = conn.cursor(dictionary=True)

    # SQL query to fetch all venues from the venue_details table in the database
    cursor.execute("SELECT * FROM venue_details")

    # Fetch all rows returned by the query and store them in the halls variable as a list of dictionaries (one dictionary per row)
    halls = cursor.fetchall()

    # Close cursor and connection to free up resources
    cursor.close()
    conn.close()

    # Return results as JSON response using Flask's jsonify function, which converts the list of dictionaries into a JSON array in the HTTP response body
    return jsonify(halls)