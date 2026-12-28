from pydantic import BaseModel,EmailStr,AnyUrl,Field,computed_field
from typing import List,Dict,Optional,Annotated

class Patient(BaseModel):
    
    name : str
    email : EmailStr
    age : int
    weight : float
    height: float
    married: bool
    allergies: Optional[List[str]]=None
    contact_details : Dict[str,str]
    


    @computed_field
    @property
    def bmi (self)-> float:
        bmi = round(self.weight/(self.height**2),2)
        return bmi
    

    
def update_patient_data(patient:Patient):
     
    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print(patient.married)
    print('bmi :', patient.bmi)
    print('updated into database')
    
patient_info ={'name':'akhil',
               'email':'akhilesh@gmail.com',
               'age':'30',
               'weight':86.5,
               'height':1.82,
               'married':True,
               'contact_details':{
                'phone':'9010100833'}
               }

patient1 = Patient(**patient_info)
update_patient_data(patient1)