"""
Script to inspect the SQLite database tables
"""
import sqlite3
from datetime import datetime

DB_PATH = "computer_use_demo.db"

def print_table_schema(cursor, table_name):
    """Print the schema of a table"""
    print(f"\n{'='*60}")
    print(f"Table: {table_name}")
    print('='*60)
    
    cursor.execute(f"PRAGMA table_info({table_name})")
    columns = cursor.fetchall()
    
    print("\nColumns:")
    print(f"{'Name':<25} {'Type':<15} {'Nullable':<10} {'Default':<15}")
    print('-'*60)
    for col in columns:
        col_id, name, col_type, not_null, default_val, pk = col
        nullable = "NO" if not_null else "YES"
        default = str(default_val) if default_val else "NULL"
        pk_marker = " (PK)" if pk else ""
        print(f"{name:<25} {col_type:<15} {nullable:<10} {default:<15}{pk_marker}")

def print_table_data(cursor, table_name):
    """Print all data from a table"""
    cursor.execute(f"SELECT * FROM {table_name}")
    rows = cursor.fetchall()
    
    print(f"\nData ({len(rows)} rows):")
    if rows:
        # Get column names
        cursor.execute(f"PRAGMA table_info({table_name})")
        columns = [col[1] for col in cursor.fetchall()]
        
        # Print header
        print('-'*60)
        for col in columns:
            print(f"{col:<20}", end=" ")
        print()
        print('-'*60)
        
        # Print rows
        for row in rows:
            for val in row:
                # Truncate long values
                val_str = str(val)
                if len(val_str) > 20:
                    val_str = val_str[:17] + "..."
                print(f"{val_str:<20}", end=" ")
            print()
    else:
        print("  (empty)")

def main():
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        
        print("="*60)
        print("DATABASE INSPECTION")
        print("="*60)
        print(f"Database: {DB_PATH}")
        print(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
        # Get all tables
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
        tables = cursor.fetchall()
        
        print(f"\nTables found: {len(tables)}")
        for table in tables:
            print(f"  - {table[0]}")
        
        # Inspect each table
        for table in tables:
            table_name = table[0]
            print_table_schema(cursor, table_name)
            print_table_data(cursor, table_name)
        
        print("\n" + "="*60)
        print("Inspection complete!")
        print("="*60)
        
        conn.close()
        
    except sqlite3.OperationalError as e:
        print(f"ERROR: {e}")
        print(f"\nDatabase file '{DB_PATH}' not found or not accessible.")
        print("Make sure to run the FastAPI server first to create the database:")
        print("  uvicorn computer_use_demo.fastapi_app:app --reload")

if __name__ == "__main__":
    main()
