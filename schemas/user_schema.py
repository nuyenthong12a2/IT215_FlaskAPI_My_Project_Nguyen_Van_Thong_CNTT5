from pydantic import BaseModel,EmailStr,ConfigDic 
from typing import Optional 

class UserBase(BaseModel):
    username:str 
    email:EmailStr 

class UserCreate(UserBase):
    password:str 

class UserResponse(UserBase):
    id:int 
    avatar_url:Optional[str]=None 
    role:str 

model_config = ConfigDic(from_attributes=True)
