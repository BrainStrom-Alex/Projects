from flask import Flask, render_template, request, redirect, url_for
import datetime as dt
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import Integer, String

app = Flask(__name__)

class Base(DeclarativeBase):
    pass
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///todo.db'
db = SQLAlchemy(model_class=Base)
db.init_app(app)

today = dt.datetime.now().date().strftime('%d-%m-%Y')

class User(db.Model):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    todo: Mapped[str] = mapped_column(String(250), unique=True, nullable=False)

class Complected(db.Model):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    completed: Mapped[str] = mapped_column(String(250), unique=True, nullable=False)

with app.app_context():
    db.create_all()

@app.route('/')
def home():
    with app.app_context():
        result = db.session.execute(db.select(User).order_by(User.id)).scalars()
        com_result = db.session.execute(db.select(Complected).order_by(Complected.id)).scalars()
        return render_template('home.html', today_date=today, result=result, c_result=com_result)

@app.route('/add', methods=['GET', 'POST'])
def add():
    todo = request.form["todo"]
    with app.app_context():
        new_todo = User(todo=todo)
        db.session.add(new_todo)
        db.session.commit()
    return redirect(url_for('home'))

@app.route('/delete/<int:id>', methods=['GET', 'POST'])
def delete_task_user(id):
    delete_ = db.session.execute(db.select(User).where(User.id == id)).scalar_one_or_none()
    if delete_:
        db.session.delete(delete_)
        db.session.commit()
    return redirect(url_for('home'))

@app.route('/delete-completed/<int:id>', methods=['GET', 'POST'])
def delete_task_completed(id):
    dele_ = db.session.execute(db.select(Complected).where(Complected.id == id)).scalar_one_or_none()
    if dele_:
        db.session.delete(dele_)
        db.session.commit()
    return redirect(url_for('home'))

@app.route('/update/<int:id>', methods=['GET', 'POST'])
def update_task(id):

    task = db.session.get(User, id)
    if task:
        complete = Complected(completed=task.todo)
        db.session.add(complete)
        db.session.delete(task)
        db.session.commit()
    return redirect(url_for('home'))


if __name__ == "__main__":
    app.run(debug=True)