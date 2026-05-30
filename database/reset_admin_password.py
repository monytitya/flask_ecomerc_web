import MySQLdb
from passlib.hash import sha256_crypt

try:
    db = MySQLdb.connect(
        host="localhost",
        user="root",
        passwd="mony2024**2000",
        db="ecomerc_flask",
        port=3308
    )
    cursor = db.cursor()
    
    # Hash for admin123
    new_password_hash = sha256_crypt.hash('admin123')
    
    # Update admin table
    cursor.execute("UPDATE admin SET password=%s WHERE email='mohsin@gmail.com'", (new_password_hash,))
    db.commit()
    print("Password for mohsin@gmail.com updated to 'admin123' successfully!")
except Exception as e:
    print(f"Error resetting password: {e}")
finally:
    if 'db' in locals():
        db.close()
