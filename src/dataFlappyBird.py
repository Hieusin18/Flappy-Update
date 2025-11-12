from os import getenv
from dotenv import load_dotenv
import pyodbc

load_dotenv()  

conn_str = getenv("SQL_CONNECTION_STRING")

def get_connection():
    
    conn = pyodbc.connect(conn_str)
    return conn


def save_player(name):
  
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("""
        IF NOT EXISTS (SELECT * FROM Players WHERE player_name = ?)
        INSERT INTO Players (player_name) VALUES (?)
    """, (name, name))
    conn.commit()
    conn.close()


def update_best_score(name, score):
    
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE Players
        SET best_score = CASE
            WHEN ? > best_score THEN ?
            ELSE best_score
        END
        WHERE player_name = ?
    """, (score, score, name))
    conn.commit()
    conn.close()

def get_top_scores(limit=10):
   
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT player_name, best_score 
        FROM Players
        ORDER BY best_score DESC, player_name ASC
        OFFSET 0 ROWS FETCH NEXT ? ROWS ONLY
    """, (limit,))
    rows = cursor.fetchall()
    conn.close()
    return [(r[0], r[1]) for r in rows]
