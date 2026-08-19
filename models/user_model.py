from sqlalchemy import Column,Integer,String 
from database import Base 

class User(Base):
    __tablename__ ="user"
    id = Column(Integer,primary_key=True,index=True)
    username = Column(String,unique=True,index=True,nullable=False)
    email = Column(String,unique=True,index=True,nullable=False)
    hashed_password = Column(String,nullable=False)
    avatar_url = Column(String,nullable=True)
    role = Column(String,default="member")


    