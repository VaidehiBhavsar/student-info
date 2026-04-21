from fastapi import FastAPI, Depends
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import declarative_base, sessionmaker, Session
from urllib.parse import quote_plus

password = quote_plus("Tisha@123")

URL = f"mysql+pymysql://root:{password}@127.0.0.1:3306/student_info"

engine = create_engine(URL)

sessionlocal = sessionmaker(bind=engine)

Base = declarative_base()


class Student(Base):
    __tablename__ = "student"

    rollno = Column(Integer, primary_key=True)
    name = Column(String(100))
    branch = Column(String(100))


Base.metadata.create_all(engine)

app = FastAPI()


def get_db():
    db = sessionlocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/student")
def read_student(db: Session = Depends(get_db)):
    
    return db.query(Student).all()


@app.post("/student")
def create_student(rollno: int, name: str, branch: str, db: Session = Depends(get_db)):
    new_s = Student(rollno=rollno, name=name, branch=branch)
    db.add(new_s)
    db.commit()
    return {"message": f"Student {name} added!"}


@app.put("/student/{rollno}")
def update_branch(rollno: int, new_branch: str, db: Session = Depends(get_db)):
    stud = db.query(Student).filter(Student.rollno == rollno).first()

    if stud:
        stud.branch = new_branch
        db.commit()
        return {"message": "Updated successfully"}

    return {"error": "Student not found"}


@app.delete("/student/{rollno}")
def delete_student(rollno: int, db: Session = Depends(get_db)):
    stud = db.query(Student).filter(Student.rollno == rollno).first()

    if stud:
        db.delete(stud)
        db.commit()
        return {"message": "Student deleted"}

    return {"error": "Not found"}