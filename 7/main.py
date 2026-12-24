from flask import Flask, render_template
import sqlite3

app = Flask(__name__)

db = sqlite3.connect('instance/cafes.db')
cursor = db.cursor()

# cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
cursor.execute("SELECT * FROM cafe")
tables = cursor.fetchall()
# for t in tables:
#     print(t[3])

@app.route('/')
def index():
    return render_template('index.html', tables=tables)

@app.route('/detail/<int:id>')
def detail(id):
    index = id-1
    return render_template('detail.html', tables=tables[index])

if __name__ == '__main__':
    app.run(debug=True)

