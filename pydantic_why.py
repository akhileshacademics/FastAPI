from pydantic import BaseModel,EmailStr,AnyUrl,Field
from typing import List,Dict,Optional,Annotated
class Patient(BaseModel):
    
    name : Annotated[str, Field(max_length=20,title='name',description='name of th patient',examples='akhil')]
    age : int = Field(gt=0,lt=120)
    email : EmailStr
    linkedin_url : AnyUrl 
    weight : Annotated[float, Field(gt=0,strict=True)]
    married: Annotated[bool,Field(default=None,description='married or not')]
    allergies:Optional[List[str]]= Field(default=None,max_length=5)
    contact_details : Dict[str,str]
    
def insert_patient_data(patient:Patient):
     
    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print(patient.email)
    print(patient.linkedin_url)
    print('inserted into database')

    
def update_patient_data(patient:Patient):
     
    print(patient.name)
    print(patient.age)
    print('updated into database')
    
patient_info ={'name':'akhil',
               'age':'30',
               'email':'akhilesh@gmail.com', 
               'linkedin_url':'http://linkedin.com',
               'contact_details':{
                'phone':'9010100833'}
               }

patient1 = Patient(**patient_info)

insert_patient_data(patient1)


