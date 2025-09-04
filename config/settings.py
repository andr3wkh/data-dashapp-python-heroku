import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv('DATABASE_URL')
if DATABASE_URL and DATABASE_URL.startswith('postgres://'):
    DATABASE_URL = DATABASE_URL.replace('postgres://', 'postgresql://')

DB_CONFIG = {
    'dbname': DATABASE_URL.path[1:],
    'user': DATABASE_URL.username,
    'password': DATABASE_URL.password,
    'host': DATABASE_URL.hostname,
    'port': DATABASE_URL.port
}