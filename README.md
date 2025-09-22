Console-Based Python + MySQL User Management App

This project is a console-based CRUD application built with Python and MySQL.
It allows you to:

Insert new users

Display all users

Update user details

Delete users

The project is structured into two Python files:

one.py → Contains the Database class (handles MySQL connection and CRUD operations).

main.py → Console-based menu system that calls the Database class to perform operations.

🚀 Features

Python-MySQL Integration using mysql-connector-python

Object-Oriented Design (Database class)

CRUD Operations:

Insert User

Fetch All Users

Update User

Delete User

Exception handling for invalid inputs

⚙️ Requirements

Python 3.7+

MySQL Server

mysql-connector-python library

Install the required library:

pip install mysql-connector-python

🛠️ MySQL Setup & Commands
1. Start MySQL server

Linux / MacOS:

    sudo service mysql start

Windows (if MySQL installed as service):

    sudo service mysql start

2. Log into MySQL
    mysql -u root -p

3. Create a new database
    CREATE DATABASE one;

4. Switch to database
    USE one;

5. Create user table manually (if not auto-created by script)
CREATE TABLE IF NOT EXISTS user (
    userID INT PRIMARY KEY,
    userName VARCHAR(200),
    phone VARCHAR(12)
);

6. Show tables
    SHOW TABLES;

7. View inserted data
    SELECT * FROM user;

8. Delete a user (example: userID = 2)
    DELETE FROM user WHERE userID = 2;

9. Drop table (optional, reset)
    DROP TABLE user;



▶️ Running the Project

Run the main script:

python main.py


You’ll see a menu like this:

************ Welcome ***********

Press 1  to insert new user
Press 2  to display all users
Press 3  to delete user
Press 4  to update user
Press 5  to exit program


Perform operations (Insert, Fetch, Update, Delete).

📌 Example Usage
Insert User
Press 1
enter userID: 1
enter userName: John
enter user Phone: 1234567890
user saved to database

Fetch All Users
Press 2
User Id :  1
user name : John
User Phone : 1234567890

⚠️ Notes

Ensure MySQL is running before starting the program.

Default credentials in one.py are:

User: root

Password: root123

Database: one

Modify them as per your MySQL setup.

📜 License

This project is for learning purposes (Python + MySQL integration).
You are free to modify and use it.