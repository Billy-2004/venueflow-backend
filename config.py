#This file stores the database connection configuration. 
# It is imported by db/mysql.py to establish a connection to the MySQL database.
# It keeps credentials separate from the main application code for better organization and security.

class Config:
    #Database server host
    MYSQL_HOST = 'localhost'
    #MySQL username
    MYSQL_USER = 'root'
    #MySQL password
    MYSQL_PASSWORD = ''
    #Name of the MySQL database we are connecting to
    MYSQL_DB = 'venue_flow'
    