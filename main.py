from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///school.db'
db = SQLAlchemy(app)

# ASSOCIATION TABLE
student_course = db.Table('student_course',
    db.Column('student_id', db.Integer, db.ForeignKey('student.id')),
    db.Column('course_id', db.Integer, db.ForeignKey('course.id'))
)

class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))

    courses = db.relationship('Course', secondary=student_course,
                              backref=db.backref('students', lazy='dynamic'))

class Course(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100))

with app.app_context():
    db.create_all()

    s1 = Student(name="Jahongir")
    c1 = Course(title="Python")
    c2 = Course(title="SQL")

    s1.courses.append(c1)
    s1.courses.append(c2)

    db.session.add(s1)
    db.session.commit()

    student = Student.query.first()
    print(student.name)

    for c in student.courses:
        print(c.title)
