from flask import Flask
import os
import mysql.connector

app = Flask(__name__)

# Read DB credentials from environment variables
db_host = os.environ.get("DB_HOST", "localhost")
db_user = os.environ.get("DB_USER", "root")
db_pass = os.environ.get("DB_PASS", "")
db_name = os.environ.get("DB_NAME", "testdb")

@app.route("/")
def hello():
    try:
        connection = mysql.connector.connect(
            host=db_host,
            user=db_user,
            password=db_pass,
            database=db_name
        )
        if connection.is_connected():
            return "Hello from Backend! Connected to DB ✅"
    except Exception as e:
        return f"Backend OK, but DB Connection Failed ❌: {e}"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
