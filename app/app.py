from flask import Flask, render_template, request, redirect, url_for
import mysql.connector
import os
import socket
import time

base_dir = os.path.abspath(os.path.dirname(__file__))
template_dir = os.path.join(base_dir, '..', 'templates')
static_dir = os.path.join(base_dir, '..', 'static')

app = Flask(__name__, template_folder=template_dir, static_folder=static_dir)

# Cache initialization state
db_initialized = False

def get_db_connection(include_db=True):
    host = os.environ.get("DB_HOST", "mysql-container")
    user = os.environ.get("DB_USER", "root")
    password = os.environ.get("DB_PASSWORD", "password")
    database = os.environ.get("DB_NAME", "assignment_db")
    
    if include_db:
        return mysql.connector.connect(
            host=host,
            user=user,
            password=password,
            database=database,
            connect_timeout=3
        )
    else:
        return mysql.connector.connect(
            host=host,
            user=user,
            password=password,
            connect_timeout=3
        )

def init_db():
    global db_initialized
    if db_initialized:
        return True
    try:
        # First connect without database to create it if it doesn't exist
        conn = get_db_connection(include_db=False)
        cursor = conn.cursor()
        cursor.execute("CREATE DATABASE IF NOT EXISTS assignment_db;")
        cursor.close()
        conn.close()

        # Connect with database to create the table
        conn = get_db_connection(include_db=True)
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS guestbook (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
                message TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
        """)
        conn.commit()
        cursor.close()
        conn.close()
        db_initialized = True
        return True
    except Exception as e:
        print(f"Database initialization failed: {e}")
        return False

@app.route("/")
def home():
    messages = []
    db_status = "Connected successfully!"
    db_connected = False
    db_time = "N/A"
    hostname = socket.gethostname()
    start_time = time.time()

    # Try to initialize DB if not already done
    init_db()

    try:
        conn = get_db_connection(include_db=True)
        db_connected = True
        cursor = conn.cursor(dictionary=True)
        
        # Get DB Server Time
        cursor.execute("SELECT NOW();")
        now_result = cursor.fetchone()
        if now_result:
            db_time = list(now_result.values())[0]

        # Fetch messages
        cursor.execute("SELECT id, name, message, created_at FROM guestbook ORDER BY created_at DESC;")
        messages = cursor.fetchall()
        
        cursor.close()
        conn.close()
        
        query_duration = (time.time() - start_time) * 1000
        db_status = f"Connected successfully! (Query time: {query_duration:.2f}ms)"
    except Exception as e:
        db_status = f"Database connection failed: {e}"
        db_connected = False

    return render_template(
        "index.html", 
        db_status=db_status, 
        db_connected=db_connected, 
        messages=messages, 
        hostname=hostname, 
        db_time=db_time
    )

@app.route("/add", methods=["POST"])
def add_message():
    name = request.form.get("name", "").strip()
    message = request.form.get("message", "").strip()

    if name and message:
        try:
            init_db()
            conn = get_db_connection(include_db=True)
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO guestbook (name, message) VALUES (%s, %s);",
                (name, message)
            )
            conn.commit()
            cursor.close()
            conn.close()
        except Exception as e:
            print(f"Failed to insert message: {e}")
            
    return redirect(url_for("home"))

@app.route("/delete/<int:message_id>", methods=["POST"])
def delete_message(message_id):
    try:
        init_db()
        conn = get_db_connection(include_db=True)
        cursor = conn.cursor()
        cursor.execute("DELETE FROM guestbook WHERE id = %s;", (message_id,))
        conn.commit()
        cursor.close()
        conn.close()
    except Exception as e:
        print(f"Failed to delete message: {e}")

    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
