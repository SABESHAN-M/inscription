import mysql.connector
import os
import sys

def split_sql_statements(sql_text):
    statements = []
    clean_lines = []
    
    # Remove single-line comments and empty lines
    for line in sql_text.split('\n'):
        stripped = line.strip()
        if not stripped:
            continue
        if stripped.startswith('--') or stripped.startswith('/*') or stripped.startswith('#'):
            continue
        clean_lines.append(line)
        
    clean_text = '\n'.join(clean_lines)
    
    # Parse character-by-character to split by ';' respecting quotes
    i = 0
    n = len(clean_text)
    current = []
    in_single_quote = False
    in_double_quote = False
    
    while i < n:
        char = clean_text[i]
        
        # Handle escape characters
        if char == '\\' and i + 1 < n:
            current.append(char)
            current.append(clean_text[i+1])
            i += 2
            continue
            
        if char == "'" and not in_double_quote:
            in_single_quote = not in_single_quote
        elif char == '"' and not in_single_quote:
            in_double_quote = not in_double_quote
            
        if char == ';' and not in_single_quote and not in_double_quote:
            stmt = "".join(current).strip()
            if stmt:
                statements.append(stmt)
            current = []
        else:
            current.append(char)
        i += 1
        
    stmt = "".join(current).strip()
    if stmt:
        statements.append(stmt)
        
    return statements

def initialize_database():
    print("[Database] Initializing Inscription Database...")

    # 1. Connect to MySQL Server (without specifying a database)
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            charset="utf8"
        )
        cursor = conn.cursor()
    except mysql.connector.Error as e:
        print("\n[Error] Could not connect to MySQL server at localhost.")
        print(f"Details: {e}")
        print("\nPlease make sure that:")
        print("1. Your MySQL server (e.g., XAMPP, WampServer, or standalone MySQL) is running.")
        print("2. The username 'root' has no password (or update this script and main.py with the correct password).")
        sys.exit(1)

    # 2. Create the database if it doesn't exist
    db_name = "inscription"
    try:
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS `{db_name}` CHARACTER SET utf8 COLLATE utf8_general_ci;")
        print(f"[Success] Database `{db_name}` checked/created successfully.")
    except mysql.connector.Error as e:
        print(f"[Error] Failed to create database: {e}")
        cursor.close()
        conn.close()
        sys.exit(1)

    # 3. Use the database
    try:
        cursor.execute(f"USE `{db_name}`;")
    except mysql.connector.Error as e:
        print(f"[Error] Failed to select database `{db_name}`: {e}")
        cursor.close()
        conn.close()
        sys.exit(1)

    # 4. Drop tables to ensure clean schema setup (standard for development initialisation)
    print("[Database] Dropping existing tables for a clean install...")
    try:
        cursor.execute("DROP TABLE IF EXISTS `user`;")
        cursor.execute("DROP TABLE IF EXISTS `admin`;")
        cursor.execute("DROP TABLE IF EXISTS `train_data`;")
        print("[Success] Old tables cleaned up.")
    except mysql.connector.Error as e:
        print(f"[Warning] Table cleanup message: {e}")

    # 5. Read and execute the SQL file
    sql_file_path = os.path.join("database", "inscription.sql")
    if not os.path.exists(sql_file_path):
        print(f"[Error] SQL dump file not found at: {sql_file_path}")
        cursor.close()
        conn.close()
        sys.exit(1)

    print(f"[File] Reading `{sql_file_path}`...")
    try:
        with open(sql_file_path, "r", encoding="utf-8") as f:
            sql_content = f.read()
    except Exception as e:
        print(f"[Error] Error reading SQL file: {e}")
        cursor.close()
        conn.close()
        sys.exit(1)

    print("[Database] Parsing SQL statements...")
    statements = split_sql_statements(sql_content)
    print(f"[Database] Found {len(statements)} statements to execute. Importing schema and data...")
    
    success_count = 0
    try:
        for stmt in statements:
            # Skip empty or meta set commands that might fail on some mysql versions
            if not stmt or stmt.upper().startswith("SET ") or stmt.upper().startswith("/*!"):
                continue
            cursor.execute(stmt)
            success_count += 1
        conn.commit()
        print(f"[Success] Executed {success_count} SQL statements successfully.")
    except mysql.connector.Error as e:
        print(f"[Error] Database import error at statement: {stmt[:100]}...")
        print(f"Details: {e}")
        cursor.close()
        conn.close()
        sys.exit(1)

    # Close connections
    cursor.close()
    conn.close()
    print("[Success] Database successfully initialized and populated!")

if __name__ == "__main__":
    initialize_database()
