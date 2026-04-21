from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

# ------------------ DB ------------------

def get_db_connection():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

def create_table():
    conn = get_db_connection()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT,
            message TEXT
        )
    ''')
    conn.commit()
    conn.close()

create_table()

# ------------------ RUTAS ------------------

@app.route('/')
def home():
    conn = get_db_connection()
    messages = conn.execute('SELECT * FROM messages').fetchall()
    conn.close()

    # Datos del portafolio
    projects = [
        {"name": "Sistema Académico", "description": "Sistema web con Django"},
        {"name": "Agenda en Ensamblador", "description": "Proyecto en emu8086"},
        {"name": "Sistema de Inventario", "description": "Sistema web MySQL"}
    ]

    skills = ["Python", "Flask", "SQL", "HTML", "CSS"]

    return render_template(
        'index.html',
        messages=messages,
        projects=projects,
        skills=skills
    )

# ------------------ CREATE ------------------

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        message = request.form['message']

        conn = get_db_connection()
        conn.execute(
            'INSERT INTO messages (name, email, message) VALUES (?, ?, ?)',
            (name, email, message)
        )
        conn.commit()
        conn.close()

        return redirect(url_for('home'))

    return render_template('contact.html')

# ------------------ UPDATE ------------------

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    conn = get_db_connection()

    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        message = request.form['message']

        conn.execute(
            'UPDATE messages SET name=?, email=?, message=? WHERE id=?',
            (name, email, message, id)
        )
        conn.commit()
        conn.close()

        return redirect(url_for('home'))

    message = conn.execute(
        'SELECT * FROM messages WHERE id=?', (id,)
    ).fetchone()
    conn.close()

    return render_template('edit.html', message=message)

# ------------------ DELETE ------------------

@app.route('/delete/<int:id>')
def delete(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM messages WHERE id=?', (id,))
    conn.commit()
    conn.close()

    return redirect(url_for('home'))

# ------------------ RUN ------------------

if __name__ == '__main__':
    app.run(debug=True)