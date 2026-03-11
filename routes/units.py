# This file contains API routes related to academic units.

from flask import Blueprint, jsonify
from db.mysql import get_db_connection

# Create blueprint for unit routes with URL prefix /units. This allows us to organize our routes into separate files.
units_bp = Blueprint("units", __name__, url_prefix="/units")


@units_bp.route("/", methods=["GET"])
def get_units():
    """
    Returns all academic units from the database.
    """

    # Connect to database using the get_db_connection function from db/mysql.py, which uses credentials from config.py
    conn = get_db_connection()

    if conn is None:
        return {"error": "Database connection failed"}, 500

    # Create cursor that returns results as dictionaries instead of tuples for easier JSON conversion
    cursor = conn.cursor(dictionary=True)

    # SQL query to fetch unit details from the unit_details table in the database
    cursor.execute("SELECT * FROM unit_details")

    # Fetch results and store them in the units variable as a list of dictionaries (one dictionary per row)
    units = cursor.fetchall()

    # Close database resources to free up connections and memory
    cursor.close()
    conn.close()

    # Return data in JSON format 
    return jsonify(units)