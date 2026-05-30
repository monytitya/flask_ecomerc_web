import MySQLdb

try:
    db = MySQLdb.connect(
        host="localhost",
        user="root",
        passwd="mony2024**2000",
        db="ecomerc_flask",
        port=3308
    )
    cursor = db.cursor()

    with open('database/reviews_schema.sql', 'r', encoding='utf-8') as f:
        sql = f.read()

    statements = []
    current_statement = ""
    for line in sql.splitlines():
        if line.startswith('--') or line.startswith('/*') or not line.strip():
            continue
        current_statement += line + "\n"
        if line.strip().endswith(';'):
            statements.append(current_statement)
            current_statement = ""

    for stmt in statements:
        if stmt.strip():
            cursor.execute(stmt)

    db.commit()
    print("Migration executed successfully!")
except Exception as e:
    print(f"Error executing migration: {e}")
finally:
    if 'db' in locals():
        db.close()
