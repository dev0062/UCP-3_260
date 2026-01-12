import sqlite3
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
DB_NAME = "arsip.db"

def connectdb():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = connectdb()
    conn.execute('''CREATE TABLE IF NOT EXISTS surat (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        nomor_surat INTEGER NOT NULL,
                        pengirim VARCHAR(100) NOT NULL,
                        perihal VARCHAR(100) NOT NULL,
                        tanggal INTEGER NOT NULL
                    );''')
    conn.commit()
    conn.close()

@app.route('/')
def index():
    conn = connectdb()
    surat = conn.execute("SELECT * FROM surat").fetchall()
    conn.close()
    return render_template('index.html', surat=surat)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        nomor_surat = request.form['nomor_surat']
        pengirim = request.form['pengirim']
        perihal = request.form['perihal']
        tanggal = request.form['tanggal']
        conn = connectdb()
        conn.execute("INSERT INTO surat (nomor_surat, pengirim, perihal, tanggal) VALUES (?, ?, ?, ?)", (nomor_surat, pengirim, perihal,tanggal))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    return render_template('add.html')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    conn = connectdb()
    surat = conn.execute("SELECT * FROM surat WHERE id = ?", (id,)).fetchone()
    if not surat:
        return "surat tidak ditemukan", 404

    if request.method == 'POST':
        nomor_surat= request.form['nomor_surat']
        pengirim = request.form['pengirim']
        perihal = request.form['perihal']
        tanggal = request.form['tanggal']
        conn.execute("UPDATE surat SET nomor_surat = ?, pengirim = ?, perihal = ?, tanggal = ? WHERE id = ?", (nomor_surat, pengirim, perihal, tanggal,id))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))

    conn.close()
    return render_template('edit.html', surat=surat)

@app.route('/delete/<int:id>')
def delete(id):
    conn = connectdb()
    conn.execute("DELETE FROM surat WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=6010, debug=True)