#create table steps
    # Create engine
    # Create session
    # Define models
    # Run migrations
    # Create tables

from sqlalchemy import create_engine , Column , Integer ,String
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

engine = create_engine('postgresql://postgres:ADMIN321@localhost:5432/alchemy',echo = False)
Session = sessionmaker(bind= engine)
session = Session()

Base = declarative_base()

class Student(Base):
    __tablename__ = 'student'
    id = Column(Integer, primary_key=True)
    name = Column(String(50), nullable= False)
    age = Column(Integer)
    grade = Column(String(50), default='To be decleared soon')

# migrate the table to reflect to the database 

Base.metadata.create_all(engine)
















