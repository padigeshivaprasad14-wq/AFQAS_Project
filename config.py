import os
import mysql.connector
from dotenv import load_dotenv
load_dotenv()
def get_db_connection():
    try:
        return mysql.connector.connect(
            host=os.getenv("DB_HOST","localhost"), user=os.getenv("DB_USER","root"),
            password=os.getenv("DB_PASSWORD","Shiva@147"), database=os.getenv("DB_NAME","afqas_db"))
    except mysql.connector.Error as exc:
        print("MySQL connection error:", exc)
        return None
