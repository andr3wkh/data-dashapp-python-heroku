import os
import psycopg2
from werkzeug.security import check_password_hash
from dotenv import load_dotenv

load_dotenv()

def is_auth(session_data):
    if not session_data:
        return False
    return session_data.get('authenticated', False)

def verify_credentials(username, password):
    db_url = os.getenv("DATABASE_URL")
    if db_url.startswith("postgres://"):
        db_url = db_url.replace("postgres://", "postgresql://", 1)

    with psycopg2.connect(db_url) as conn:
        cur = conn.cursor()
        cur.execute('SELECT pwhash FROM users WHERE "user" = %s', (username,))
        result = cur.fetchone()

    if result and check_password_hash(result[0], password):
        return True
    return False
