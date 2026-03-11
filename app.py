#This is the main entry point for the Flask application.
# It sets up the Flask app, registers the blueprints for different routes, and defines a simple index route.
# The app is run in debug mode for development purposes.
# It creates the Flask server and listens for incoming requests, routing them to the appropriate handlers defined in the blueprints.
# Register all API route blueprints for units, halls, and timetable to the Flask app.

from flask import Flask

# Import blueprints for different API routes(routes/units.py, routes/halls.py, routes/timetable.py)-route modules.
from routes.units import units_bp
from routes.halls import halls_bp
from routes.timetable import timetable_bp

# Create Flask app instance and register blueprints for API routes. Each blueprint corresponds to a set of related endpoints (units, halls, timetable).
app = Flask(__name__)

# Register blueprints for different API routes to the Flask app.
#This allows us to organize our routes into separate files.
app.register_blueprint(units_bp)
app.register_blueprint(halls_bp)
app.register_blueprint(timetable_bp)

@app.route('/')
def index():
    #Basic route to check if the API/backend server is running. It returns a simple JSON response indicating the status of the API.
    return {"status": "VenueFlow Backend is running 🚀"}

# Run the Flask app in debug mode. 
# This allows for easier development and debugging by providing detailed error messages and auto-reloading the server on code changes.
if __name__ == '__main__':
    app.run(debug=True)