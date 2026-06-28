import mysql.connector
import pandas as pd

from dotenv import load_dotenv
import os

load_dotenv()

MYSQL_HOST = os.getenv("MYSQL_HOST")
MYSQL_USER = os.getenv("MYSQL_USER")
MYSQL_PASSWORD = os.getenv("MYSQL_PASSWORD")
MYSQL_DATABASE = os.getenv("MYSQL_DATABASE")
MYSQL_PORT = int(os.getenv("MYSQL_PORT"))

def get_connection():
    return mysql.connector.connect(
        host=MYSQL_HOST,
        user=MYSQL_USER,
        password=MYSQL_PASSWORD,
        database=MYSQL_DATABASE,
        port=MYSQL_PORT
    )

# ================== USER AUTH FUNCTIONS ==================
def save_user(name, email, password):
    conn = get_connection()
    c = conn.cursor()
    try:
        c.execute(
            "INSERT INTO users (name, email, password) VALUES (%s, %s, %s)",
            (name, email, password)
        )
        conn.commit()
        return True
    except mysql.connector.IntegrityError:
        # Email already exists 
        return False
    finally:
        c.close()
        conn.close()

def check_login(email, password):
    conn = get_connection()
    c = conn.cursor()
    c.execute(
        "SELECT * FROM users WHERE email=%s AND password=%s",
        (email, password)
    )
    result = c.fetchone()
    c.close()
    conn.close()
    return result is not None

def get_name_by_email(email):
    conn = get_connection()
    c = conn.cursor()
    c.execute(
        "SELECT name FROM users WHERE email=%s",
        (email,)
    )
    result = c.fetchone()
    c.close()
    conn.close()
    return result[0] if result else ""

# ================== PROMPT & FEEDBACK HISTORY ==================

def save_prompt_history(user_email, prompt, content_type):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO prompt_history (Timestamp, User, Prompt, Content_Type) VALUES (NOW(), %s, %s, %s)",
        (user_email, prompt, content_type)
    )
    conn.commit()
    cur.close()
    conn.close()

def save_feedback_log(user_email, prompt, content_type, output, feedback):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO feedback_log (Timestamp, User, Prompt, Content_Type, Output, Feedback) VALUES (NOW(), %s, %s, %s, %s, %s)",
        (user_email, prompt, content_type, output, feedback)
    )
    conn.commit()
    cur.close()
    conn.close()

def get_user_prompt_history(user_email, limit=10):
    conn = get_connection()
    query = (
        "SELECT Timestamp, Prompt, Content_Type FROM prompt_history "
        "WHERE User = %s ORDER BY Timestamp DESC LIMIT %s"
    )
    df = pd.read_sql(query, conn, params=(user_email, limit))
    conn.close()
    return df

def get_user_feedback_log(user_email, limit=10):
    conn = get_connection()
    query = (
        "SELECT Timestamp, Prompt, Content_Type, Output, Feedback FROM feedback_log "
        "WHERE User = %s ORDER BY Timestamp DESC LIMIT %s"
    )
    df = pd.read_sql(query, conn, params=(user_email, limit))
    conn.close()
    return df

def get_feedback_summary():
    conn = get_connection()
    query = "SELECT Feedback FROM feedback_log"
    df = pd.read_sql(query, conn)
    conn.close()
    return df

