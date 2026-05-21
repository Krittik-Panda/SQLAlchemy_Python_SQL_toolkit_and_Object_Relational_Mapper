# operations

    # Fetch all records
    # Fetch ordered records
    # Fetch filtered records
    # Count matching records


from student import Student # import table
from sqlalchemy.orm import sessionmaker

from sqlalchemy import create_engine , Column , Integer ,String , or_

engine = create_engine('postgresql://postgres:ADMIN321@localhost:5432/alchemy',echo = False)
Session = sessionmaker(bind= engine)
session = Session()

#get all data 

students = session.query(Student)
for stu in students: #stu are objects
    print(stu.name , stu.age, stu.grade)


# # get data in order 

students = session.query(Student).order_by(Student.age)
for stu in students: #stu are objects
    print(stu.name , stu.age, stu.grade)

# fetch filtered records

students = session.query(Student).filter(Student.name=="krittik")
for stu in students: #stu are objects
    print(stu.name , stu.age, stu.grade)
 
# filter on multiple names 
students = session.query(Student).filter(or_(Student.name=="krittik", Student.name =="halal"))

# there are many more functions like or_ in the official documentation
for stu in students: #stu are objects
    print(stu.name , stu.age, stu.grade) 



#count matching records

students_count = session.query(Student).filter(or_(Student.name=="krittik", Student.name =="halal")).count()
print(students_count)
