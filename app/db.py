import os
import mysql.connector
from mysql.connector import pooling

_pool = None

def init_db_pool():
    global _pool

    # print("DB_USER:", os.getenv("DB_USER"))
    # print("DB_PASSWORD:", repr(os.getenv("DB_PASSWORD")))
    # print("DB_HOST:", os.getenv("DB_HOST"))
    # print("DB_NAME:", os.getenv("DB_NAME"))
    if _pool is None:
        _pool = pooling.MySQLConnectionPool(
            pool_name="traffic_pool",
            pool_size=5,
            pool_reset_session=True,
            host=os.getenv("DB_HOST", "localhost"),
            port=int(os.getenv("DB_PORT", "3306")),
            user=os.getenv("DB_USER", "root"),
            password=os.getenv("DB_PASSWORD", ""),
            database=os.getenv("DB_NAME", "traffic_db"),
            charset="utf8mb4",
            autocommit=True,
        )

def get_conn():
    if _pool is None:
        init_db_pool()
    return _pool.get_connection()

def query(sql, params=None, fetch="all"):
    conn = get_conn()
    try:
        with conn.cursor(dictionary=True) as cur:
            cur.execute(sql, params or ())
            if cur.with_rows:
                if fetch == "one":
                    return cur.fetchone()
                return cur.fetchall()
            else:
                return cur.rowcount
    finally:
        conn.close()
