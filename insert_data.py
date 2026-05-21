#steps for insert date 
    # Create model object
    # Add object using session
    # Commit session changes

from student import Student # import table
from sqlalchemy.orm import sessionmaker

from sqlalchemy import create_engine , Column , Integer ,String

engine = create_engine('postgresql://postgres:ADMIN321@localhost:5432/alchemy',echo = False)
Session = sessionmaker(bind= engine)
session = Session()

student1 = Student(name = 'krittik', age = 22 , grade = '4th year')
session.add(student1)

student2 = Student(name = 'halal', age = 22)
session.add(student2)

student3 = Student(name = 'baliyar sing', age = 22 , grade = 'okok')
student4 = Student(name = 'holo', age = 20 , grade = 'thik thak')
student5 = Student(name = 'jolpa', age = 24)

session.add_all([student3,student4,student5])

session.commit()
