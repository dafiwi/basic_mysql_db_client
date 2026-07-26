# Basic MySQL DB Client

This Python client program for MySQL executes basic database operations like reading, creating, updating and deleting entries.

The program was tested successfully with Windows 11 and Linux.
It connects you to your local MySQL database.

**USE AT YOUR OWN RISK!**

This Python program is provided "as is" without any warranties or guarantees.

- The author is **not responsible** for any data loss, file corruption, or other damages caused by using this program.
- **Always create a full backup** of your data before running the program.
- Test it on a copy of your files first.
- The program will not work as you wish if directory and file paths are not correct.

By using this program, you agree to assume all risks and indemnify the author from any claims.

## Notes

Run this program in the console to start a menu and then choose a function to execute it.
The program makes changes to your database (except when you just read), if your database is connected. 
It also shows the SQL statement for every function.

## Tech Stack
- Python 3.14+
- Libraries: mysql-connector-python, sys

## Installation
### Requirements
- Python 3.14 or higher.

git clone https://github.com/dafiwi/basic_mysql_db_client.git

cd path/to/program-directory

pip install -r requirements.txt

chmod +x basic_mysql_db_client.py
./basic_mysql_db_client.py

OR

python3 basic_mysql_db_client.py

OR

python basic_mysql_db_client.py

## License
This project is licensed under the MIT License. See [LICENSE](LICENSE). Copyright (c) dafiwi/2026 (https://github.com/dafiwi/basic_mysql_db_client).
