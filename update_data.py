# steps for update 

    # Retrieve record
    # Modify field values
    # Commit transaction


from student import Student # import table
from sqlalchemy.orm import sessionmaker

from sqlalchemy import create_engine , Column , Integer ,String

engine = create_engine('postgresql://postgres:ADMIN321@localhost:5432/alchemy',echo = False)
Session = sessionmaker(bind= engine)
session = Session()

students = session.query(Student).filter(Student.name == "krittik") #`filter_by()` is simpler and only supports keyword-based equality checks, while `filter()` is more powerful and supports complex SQL expressions (`>`, `<`, `or_`, `like`, multiple conditions, etc.).
for stu in students:
    stu.name = "kevin" # update
    session.commit()

students = session.query(Student)
for stu in students:
    print(stu.name)