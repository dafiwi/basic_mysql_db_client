#!/usr/bin/env python3
# -*- coding: utf-8 -*-


import mysql.connector  # mysql-connector-python
import sys


DATABASE_HOST = "localhost"
DATABASE_PORT = 3306
DATABASE_USER = "root"
DATABASE_PASSWORD = "DATABASE_PASSWORD"
VALUE_PLACEHOLDER = "%s"


# Internal Functions

def connect_to_database():
    database_password = input("\nPlease enter the database password: ")  # Comment out this line if you enter your password in DATABASE_PASSWORD

    try:
        connection = mysql.connector.connect(host=DATABASE_HOST, port=DATABASE_PORT, user=DATABASE_USER, password=database_password, use_pure=True)
        if connection.is_connected():
            cursor = connection.cursor()
    except mysql.connector.Error as error:
        print(f"\n{error}")
        print("Error: You are not connected to your MySQL database.")

    return connection, cursor


def close_database_connection(cursor, connection):
    cursor.close()
    connection.close()


def enter_database_name():
    database_name = input("\nPlease enter the database name: ")
    return database_name


def enter_table_name():
    table_name = input("\nPlease enter the table name: ")
    return table_name


def enter_column_name():
    column_name = input("\nPlease enter the column name: ")
    return column_name


def enter_column_value():
    column_value = input("\nPlease enter the column value: ")
    return column_value


def enter_column_order():
    column_order = input("\nPlease enter the column order (ASC/DESC): ").upper()
    if column_order == "ASC" or column_order == "DESC":
        return column_order
    else:
        print("\nError: Please enter a valid column order next time (ASC or DESC).")
        sys.exit(1)


def enter_column_data_type():
    column_data_type = input("\nPlease enter the column data type: ")
    return column_data_type


def enter_id_value():
    id_value = input("\nPlease enter the id value: ")
    return id_value


def enter_index_name():
    index_name = input("\nPlease enter the index name: ")
    return index_name


def enter_multiple_column_names():
    columns = []

    print("\nPress Enter without typing a column name to finish.\n")
    while True:
        column = input("Please enter the column name: ")
        if column == "":
            break
        columns.append(column)

    return columns


def print_sql_statement(sql):
    print(f"\n{sql}\n")


def choose_print_view(cursor):
    print("\nViews:")
    print("\n1 Table view")
    print("2 Detail view")
    print("\nPress Enter to choose the table view.")
    view_choice = input("\nPlease choose your view: ")
    if view_choice == "1" or view_choice == "":
        print_entries_as_a_table(cursor)
    elif view_choice == "2":
        print_entries_in_the_detail_view(cursor)
    else:
        print_entries_as_a_table(cursor)


def print_entries_in_the_detail_view(cursor):
    columns = [column[0] for column in cursor.description]
    entries = cursor.fetchall()

    for entry in entries:
        print()
        for column, value in zip(columns, entry):
            print(f"{column}: {value}")


def print_entries_as_a_table(cursor):
    rows = cursor.fetchall()
    if not rows:
        print("\nPrint error: cursor.fetchall() did not deliver any results.")
        return

    print(f"\n{len(rows)} row(s)\n")
    headers = [column[0] for column in cursor.description]
    widths = []
    for i, header in enumerate(headers):
        max_width = len(str(header))
        for row in rows:
            max_width = max(max_width, len(str(row[i])))
        widths.append(max_width)

    for header, width in zip(headers, widths):
        print(f"{header:<{width}}", end="  ")
    print()
    for row in rows:
        for value, width in zip(row, widths):
            print(f"{str(value):<{width}}", end="  ")
        print()



# SQL Statement Functions

def create_a_database():
    database_name = enter_database_name()
    connection, cursor = connect_to_database()
    sql = f"CREATE DATABASE IF NOT EXISTS {database_name};"
    print_sql_statement(sql)

    cursor.execute(sql)
    connection.commit()
    print(f"The database {database_name} has been created successfully.")

    close_database_connection(cursor, connection)


def create_a_table():
    database_name = enter_database_name()
    table_name = enter_table_name()
    connection, cursor = connect_to_database()
    columns = []

    create_auto_increment_primary_key = input("\nDo you want to create an id as an INT AUTO_INCREMENT PRIMARY KEY? yes/no: ")
    if create_auto_increment_primary_key == "yes":
        columns.append(f"id INT AUTO_INCREMENT PRIMARY KEY")
    print("\nPlease enter the column names of the table and their data types.")
    print("Enter the following additional options after the data types if needed: NOT NULL, UNIQUE, DEFAULT, AUTO_INCREMENT, PRIMARY KEY")
    print("Press Enter without typing a column name to finish.\n")

    while True:
        column_name = input("Column name: ").strip()
        if column_name == "":
            break
        column_data_type = input("Data type (TINYINT, SMALLINT, INT, FLOAT, DECIMAL, CHAR(n), VARCHAR(n), TINYTEXT, TEXT, DATE, TIME, DATETIME, TIMESTAMP, YEAR, BOOLEAN, BLOB): "
        ).strip()
        columns.append(f"{column_name} {column_data_type}")

    sql = f"""
            CREATE TABLE IF NOT EXISTS `{database_name}`.`{table_name}` (
                {', '.join(columns)}
            );
            """
    print_sql_statement(sql)

    cursor.execute(sql)
    connection.commit()
    print(f"The table {database_name}.{table_name} has been created successfully.")

    close_database_connection(cursor, connection)


def add_an_entry_to_a_table():
    database_name = enter_database_name()
    table_name = enter_table_name()
    connection, cursor = connect_to_database()

    cursor.execute(f"SHOW COLUMNS FROM `{database_name}`.`{table_name}`;")
    columns = cursor.fetchall()
    column_names = []
    column_values = []
    print("\nPlease enter the column values for the new entry.\n")

    for column in columns:
        column_name = column[0]
        additional_option = column[5]
        if additional_option == "auto_increment":
            continue

        column_value = input(f"{column_name}: ")
        column_names.append(f"`{column_name}`")
        column_values.append(column_value)

    placeholders = ", ".join([VALUE_PLACEHOLDER] * len(column_values))
    sql = f"""
        INSERT INTO `{database_name}`.`{table_name}`
        ({", ".join(column_names)})
        VALUES ({placeholders});
        """
    print_sql_statement(sql)

    cursor.execute(sql, column_values)
    connection.commit()
    print("The entry has been inserted successfully.")

    close_database_connection(cursor, connection)


def update_a_column_value_in_an_entry():
    database_name = enter_database_name()
    table_name = enter_table_name()
    column_name = enter_column_name()
    column_value = enter_column_value()
    id_value = enter_id_value()

    connection, cursor = connect_to_database()
    sql = f"UPDATE {database_name}.{table_name} SET {column_name} = {VALUE_PLACEHOLDER} WHERE id = {VALUE_PLACEHOLDER};"
    print_sql_statement(sql)
    cursor.execute(sql, (column_value, id_value))
    connection.commit()
    print(f"The entry with the id {id_value} has been updated successfully.")

    close_database_connection(cursor, connection)


def get_all_entries_from_a_table():
    database_name = enter_database_name()
    table_name = enter_table_name()
    connection, cursor = connect_to_database()
    sql = f"SELECT * FROM {database_name}.{table_name};"
    print_sql_statement(sql)

    cursor.execute(sql)
    choose_print_view(cursor)

    close_database_connection(cursor, connection)


def get_a_specified_entry_from_a_table():
    database_name = enter_database_name()
    table_name = enter_table_name()
    id_value = enter_id_value()
    connection, cursor = connect_to_database()
    sql = f"SELECT * FROM {database_name}.{table_name} WHERE id = {VALUE_PLACEHOLDER};"
    print_sql_statement(sql)

    cursor.execute(sql, (id_value,))
    print_entries_in_the_detail_view(cursor)

    close_database_connection(cursor, connection)


def get_all_entries_from_a_table_ordered_by_column():
    database_name = enter_database_name()
    table_name = enter_table_name()
    column_name = enter_column_name()
    column_order = enter_column_order()
    connection, cursor = connect_to_database()
    sql = f"SELECT * FROM {database_name}.{table_name} ORDER BY {column_name} {column_order};"
    print_sql_statement(sql)

    cursor.execute(sql)
    choose_print_view(cursor)

    close_database_connection(cursor, connection)


def get_table_entries_filtered_by_column():
    database_name = enter_database_name()
    table_name = enter_table_name()
    column_name = enter_column_name()
    column_value = enter_column_value()
    connection, cursor = connect_to_database()
    sql = f"SELECT * FROM {database_name}.{table_name} WHERE {column_name} = {VALUE_PLACEHOLDER};"
    print(f"\nSELECT * FROM {database_name}.{table_name} WHERE {column_name} = {column_value};\n")

    cursor.execute(sql, (column_value,))
    choose_print_view(cursor)

    close_database_connection(cursor, connection)


def get_joined_entries_from_two_tables():
    join_type = input("Please enter join type (INNER, LEFT, RIGHT): ").upper().strip()

    if join_type == "INNER" or join_type == "LEFT" or join_type == "RIGHT":
        database_name = enter_database_name()
        print("\nYou have to enter the name of the first table.")
        table_name_1 = enter_table_name()
        print("\nYou have to enter the name of the second table.")
        table_name_2 = enter_table_name()

        print(f"\nYou have to choose columns from {table_name_1}.")
        table_1_columns = enter_multiple_column_names()
        print(f"\nYou have to choose columns from {table_name_2}.")
        table_2_columns = enter_multiple_column_names()
        print(f"\nWhich column from {table_name_2} should have an alias name?")
        alias_column = enter_column_name()
        print("\nYou have to enter the alias name for the alias column.")
        column_alias_name = enter_column_name()

        print(f"\nWhich column from {table_name_1} should be joined with the associated column in {table_name_2}?")
        join_column_table_1 = enter_column_name()
        print(f"\nWhich column from {table_name_2} should be joined with the associated column in {table_name_1}?")
        join_column_table_2 = enter_column_name()

        connection, cursor = connect_to_database()
        select_columns = []

        for column in table_1_columns:
            select_columns.append(
                f"{database_name}.{table_name_1}.{column}"
            )

        for column in table_2_columns:
            if column == alias_column:
                select_columns.append(
                    f"{database_name}.{table_name_2}.{column} AS {column_alias_name}"
                )
            else:
                select_columns.append(
                    f"{database_name}.{table_name_2}.{column}"
                )

        sql = f"""
            SELECT {', '.join(select_columns)}
            FROM {database_name}.{table_name_1}
            {join_type} JOIN {database_name}.{table_name_2}
                ON {database_name}.{table_name_1}.{join_column_table_1}
                 = {database_name}.{table_name_2}.{join_column_table_2};
        """
        print_sql_statement(sql)

        cursor.execute(sql)
        choose_print_view(cursor)

        close_database_connection(cursor, connection)
    else:
        print("\nError: You have to enter either INNER or LEFT or RIGHT.")
        sys.exit(1)


def create_an_index():
    database_name = enter_database_name()
    table_name = enter_table_name()
    column_name = enter_column_name()
    index_name = enter_index_name()
    connection, cursor = connect_to_database()
    sql = f"CREATE INDEX {index_name} ON {database_name}.{table_name} ({column_name});"
    print_sql_statement(sql)

    cursor.execute(sql)
    connection.commit()
    print(f"The index {index_name} has been created successfully for the {column_name} column in the table {database_name}.{table_name}.")

    close_database_connection(cursor, connection)


def get_indexes_in_a_database():
    database_name = enter_database_name()
    connection, cursor = connect_to_database()

    sql = f"""
        SELECT
            table_name,
            index_name,
            column_name,
            non_unique,
            index_type
        FROM information_schema.statistics
        WHERE table_schema = '{database_name}'
        ORDER BY table_name, index_name, seq_in_index;
    """
    print_sql_statement(sql)

    cursor.execute(sql)
    choose_print_view(cursor)

    close_database_connection(cursor, connection)


def get_indexes_in_a_table():
    database_name = enter_database_name()
    table_name = enter_table_name()
    connection, cursor = connect_to_database()
    sql = f"SHOW INDEX FROM {database_name}.{table_name};"
    print_sql_statement(sql)

    cursor.execute(sql)
    choose_print_view(cursor)

    close_database_connection(cursor, connection)


def delete_an_index():
    database_name = enter_database_name()
    table_name = enter_table_name()
    index_name = enter_index_name()
    connection, cursor = connect_to_database()
    sql = f"DROP INDEX {index_name} ON {database_name}.{table_name};"
    print_sql_statement(sql)

    cursor.execute(sql)
    connection.commit()
    print(f"The index {index_name} in the table {database_name}.{table_name} has been deleted successfully.")

    close_database_connection(cursor, connection)


def add_a_column_to_a_table():
    database_name = enter_database_name()
    table_name = enter_table_name()
    column_name = enter_column_name()
    column_data_type = enter_column_data_type()
    connection, cursor = connect_to_database()
    sql = f"ALTER TABLE {database_name}.{table_name} ADD {column_name} {column_data_type};"
    print_sql_statement(sql)

    cursor.execute(sql)
    connection.commit()
    print(f"The column {column_name} with the data type {column_data_type} has been added successfully to the table {database_name}.{table_name}.")

    close_database_connection(cursor, connection)


def get_databases():
    connection, cursor = connect_to_database()
    sql = "SHOW DATABASES;"
    print_sql_statement(sql)

    cursor.execute(sql)
    print_entries_as_a_table(cursor)

    close_database_connection(cursor, connection)


def get_tables():
    database_name = enter_database_name()
    connection, cursor = connect_to_database()
    sql = f"SHOW TABLES FROM {database_name};"
    print_sql_statement(sql)

    cursor.execute(sql)
    print_entries_as_a_table(cursor)

    close_database_connection(cursor, connection)


def delete_a_specified_entry_in_a_table():
    database_name = enter_database_name()
    table_name = enter_table_name()
    id_value = enter_id_value()
    connection, cursor = connect_to_database()
    sql = f"DELETE FROM {database_name}.{table_name} WHERE id = {VALUE_PLACEHOLDER};"
    print_sql_statement(sql)

    cursor.execute(sql, (id_value,))
    connection.commit()
    print(f"The entry with the id {id_value} in the table {database_name}.{table_name} has been deleted successfully.")

    close_database_connection(cursor, connection)


def empty_a_table():
    database_name = enter_database_name()
    table_name = enter_table_name()
    connection, cursor = connect_to_database()
    sql = f"TRUNCATE TABLE {database_name}.{table_name};"
    confirmation = input(f"\nDo you really want to empty the table {database_name}.{table_name}? (yes/no): ")
    if confirmation == "yes":
        print_sql_statement(sql)

        cursor.execute(sql)
        connection.commit()
        print(f"The table {database_name}.{table_name} has been emptied successfully.")

        close_database_connection(cursor, connection)
    else:
        print(f"\nYou did not empty the table {database_name}.{table_name}.")
        sys.exit(0)


def delete_a_table():
    database_name = enter_database_name()
    table_name = enter_table_name()
    connection, cursor = connect_to_database()
    sql = f"DROP TABLE IF EXISTS {database_name}.{table_name};"
    confirmation = input(f"\nDo you really want to delete the table {database_name}.{table_name}? (yes/no): ")
    if confirmation == "yes":
        print_sql_statement(sql)

        cursor.execute(sql)
        connection.commit()
        print(f"The table {database_name}.{table_name} has been deleted successfully.")

        close_database_connection(cursor, connection)
    else:
        print(f"\nYou did not delete the table {database_name}.{table_name}.")
        sys.exit(0)


def delete_a_database():
    database_name = enter_database_name()
    connection, cursor = connect_to_database()
    sql = f"DROP DATABASE IF EXISTS {database_name};"
    confirmation = input(f"\nDo you really want to delete the database {database_name}? (yes/no): ")
    if confirmation == "yes":
        print_sql_statement(sql)

        cursor.execute(sql)
        connection.commit()
        print(f"The database {database_name} has been deleted successfully.")

        close_database_connection(cursor, connection)
    else:
        print(f"\nYou did not delete the database {database_name}.")
        sys.exit(0)



functions = {
    "1": create_a_database,
    "2": create_a_table,
    "3": add_an_entry_to_a_table,
    "4": update_a_column_value_in_an_entry,
    "10": get_all_entries_from_a_table,
    "11": get_a_specified_entry_from_a_table,
    "12": get_all_entries_from_a_table_ordered_by_column,
    "13": get_table_entries_filtered_by_column,
    "20": get_joined_entries_from_two_tables,
    "60": create_an_index,
    "61": get_indexes_in_a_database,
    "62": get_indexes_in_a_table,
    "63": delete_an_index,
    "70": add_a_column_to_a_table,
    "80": get_databases,
    "81": get_tables,
    "96": delete_a_specified_entry_in_a_table,
    "97": empty_a_table,
    "98": delete_a_table,
    "99": delete_a_database,
}



def main():
    print("\nSQL Statement Functions:\n")
    for key, function in functions.items():
        print(f"{key}: {function.__name__}")

    function_choice = input(
        "\nEnter the number of the function you want to execute (or QUIT to exit the program): ").strip()

    if function_choice == "QUIT":
        sys.exit()
    elif function_choice in functions:
        functions[function_choice]()
    else:
        print(function_choice + " does not exist.")

if __name__ == "__main__":
    main()
