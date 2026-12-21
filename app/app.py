from flask import Flask, request, render_template, redirect, url_for
import sqlite3
import os

DB_PATH = os.environ.get('DB_PATH', 'blog.db')

app = Flask(__name__)


def get_conn():
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


# Initialize database
conn = get_conn()

conn.execute('''
CREATE TABLE IF NOT EXISTS posts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    body TEXT NOT NULL,
    created_at TEXT
)
''')

# Add created_at to existing databases if it doesn't exist
columns = conn.execute("PRAGMA table_info(posts)").fetchall()

if not any(column['name'] == 'created_at' for column in columns):
    conn.execute("ALTER TABLE posts ADD COLUMN created_at TEXT")

# Give existing posts a publication date

conn.commit()


@app.route('/')
def index():
    search_query = request.args.get('q', '').strip()

    if search_query:
        cur = conn.execute(
            """
            SELECT * FROM posts
            WHERE title LIKE ? OR body LIKE ?
            ORDER BY id DESC
            """,
            (f'%{search_query}%', f'%{search_query}%')
        )
    else:
        cur = conn.execute(
            'SELECT * FROM posts ORDER BY id DESC'
        )

    posts = cur.fetchall()

    return render_template(
        'index.html',
        posts=posts,
        search_query=search_query
    )


@app.route('/post', methods=['POST'])
def post():
    title = request.form['title']
    body = request.form['body']

    conn.execute(
        '''INSERT INTO posts (title, body, created_at)
           VALUES (?, ?, strftime('%d %B %Y', 'now', 'localtime'))''',
        (title, body)
    )

    conn.commit()

    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
