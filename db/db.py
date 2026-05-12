import sqlite3
 
class AdapterDB():
 
    def __init__(self):
        self.db = 'news.db'
        self.create_table()
 
 
    def create_table(self):
        connection = sqlite3.connect(self.db)
        cursor = connection.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS posts (
                       id INTEGER PRIMARY KEY AUTOINCREMENT,
                       title TEXT NOT NULL,
                       source TEXT,
                       url TEXT,
                       author TEXT,
                       rating INTEGER,
                       date TEXT,
                       full_text TEXT,
                       ton TEXT,
                       txt TEXT
                       )
                       ''')
        connection.commit()
 
        connection.close()
        return True
 
    def insert_article(self,
                       source,
                       title,
                       url,
                       author,
                       rating,
                       date,
                       full_text,
                       ton,
                       txt
                       ):
        connection = sqlite3.connect(self.db)
        cursor = connection.cursor()
        data  = [title, source, url, author, rating, date, full_text, ton, txt]
        cursor.execute('''
                       INSERT INTO posts (title, source, url, author, rating, date, full_text, ton, txt)
                       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?) 
                       ''',    
                       data

        )
 
        connection.commit()
        connection.close()
        return cursor.lastrowid