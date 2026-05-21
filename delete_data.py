# steps of the deletion
    # get the record
    # delete the recod 
    # commit the changes , here delete

from student import Student # import table
from sqlalchemy.orm import sessionmaker

from sqlalchemy import create_engine , Column , Integer ,String

engine = create_engine('postgresql://postgres:ADMIN321@localhost:5432/alchemy',echo = False)
Session = sessionmaker(bind= engine)
session = Session()

students = session.query(Student).filter(Student.name == "kevin")
for stu in students:
    session.delete(stu)
    session.commit()

students = session.query(Student)
for stu in students:
    print(stu.name)