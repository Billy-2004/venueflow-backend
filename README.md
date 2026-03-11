# VenueFlow Backend

## Project Overview
VenueFlow is a Flask-based backend system designed to manage university venue scheduling and timetables.  
The system connects to a MySQL database and provides RESTful APIs to retrieve information about venues, academic units, and scheduled classes.

The backend also includes *timetable filtering and clash detection* to help prevent scheduling conflicts.

---

## Technologies Used
- Python
- Flask
- MySQL
- MySQL Connector for Python
- Postman (for API testing)

---

## Database Structure

The system uses a MySQL database named:

venue_flow

### Tables

1. venue_details
   - venue_name (Primary Key)
   - department
   - capacity

2. unit_details
   - unit_code (Primary Key)
   - unit_title
   - lecturer_name

3. scheduel_table
   - day_of_the_week
   - start_time
   - end_time
   - unit_code (Foreign Key)
   - venue_name (Foreign Key)

This table stores the weekly class schedule.

---

## Project Structure

venue-flow-backend

app.py  
config.py  
requirements.txt  

db/  
 mysql.py  

routes/  
 halls.py  
 units.py  
 timetable.py  

services/  
 clash_detection.py  

---

## Installation and Setup

### 1 Install Python dependencies

pip install -r requirements.txt

### 2 Setup MySQL Database

Create a database named:

venue_flow

Import the provided SQL dump file into MySQL.

### 3 Configure Database Connection

Edit config.py if needed:

MYSQL_HOST = "localhost"  
MYSQL_USER = "root"  
MYSQL_PASSWORD = ""  
MYSQL_DB = "venue_flow"

### 4 Run the Backend Server

python app.py

The server will start at:

http://127.0.0.1:5000

---

## API Endpoints

### 1 Check Server Status

GET /

Returns a message confirming the server is running.

---

### 2 Get All Venues

GET /halls

Returns all available venues.

---

### 3 Get All Units

GET /units

Returns all academic units with lecturer names.

---

### 4 Get Full Timetable

GET /timetable

Returns all timetable entries.

---

### 5 Get Timetable by Day

GET /timetable/<day>

Example:

GET /timetable/Monday

Returns all classes scheduled on a specific day.

---

### 6 Get Joined Timetable Data

GET /timetable/full

Returns timetable data combined with unit and venue information using SQL joins.

---

### 7 Detect Timetable Clashes

GET /timetable/clashes

Detects if two classes are scheduled in the same venue at the same time.

---

## Testing the APIs

The APIs can be tested using:

Postman

Example request:

GET http://127.0.0.1:5000/timetable

---

## Features

- Flask REST API backend
- MySQL database integration
- Venue management
- Unit management
- Timetable retrieval
- Timetable filtering by day
- Venue clash detection

---

## Future Improvements

- Add timetable creation and update APIs
- Add lecturer clash detection
- Add authentication for administrators
- Add frontend interface for timetable visualization

---

## Author

Project developed as part of a backend system demonstration using Flask and MySQL.