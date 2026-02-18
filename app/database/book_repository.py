import sqlite3

def SaveBook(conn: sqlite3.Connection, book : dict):
    cur = conn.cursor()
