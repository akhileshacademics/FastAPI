from fastapi import FastAPI, HTTPException,Path, Query
from fastapi.responses import JSONResponse
import json
from pydantic import BaseModel,EmailStr,AnyUrl,Field,computed_field
from typing import List,Dict,Optional,Annotated,Literal

app = FastAPI()

class patient(BaseModel):
    
    id : Annotated[str,Field(..., description='id of the patient',examples=['P001'])]
    name:  Annotated[str, Field(..., description='name opf the patient', example= 'Akhil')]
    city : Annotated[str, Field(..., description='city where the patient stays')]
    age : Annotated[int, Field(..., gt=0,lt=90,description='age of the patient')]
    gender : Annotated[Literal['male','female','others'],Field(...,description='gender of the patient')]
    height : Annotated[float, Field(...,gt=0,description='height of the patient in cms')]
    weight : Annotated[float, Field(...,gt=0,description='weight of the patient in kgs')]
    
    @computed_field
    @property
    def bmi (self)->float:
        bmi= round(self.weight/(self.height**2),2)
        return bmi
    
    @computed_field
    @property
    def verdict (self)->str:
        if self.bmi < 18.5:
            return 'underweight'
        elif self.bmi <25:
            return " normal"
        
        elif self.bmi <30:
            return 'need care'
        else :
            return 'obese'
             
    

def load_data():
    with open('patients.json', 'r') as f:
        data = json.load(f)
    
    return data

def save_data(data):
    with open('patients.json', 'w') as f:
            json.dump(data, f)

@app.get("/")
def hello(): 
    return {'message':'Patient Management System API '}

@app.get("/about")
def about():
    return{'message':'Fully functional API to manage your patients records'}


@app.get('/view')
def view():
    data = load_data()
    
    return data

@app.get('/view/{patient_id}')
def view_patient(patient_id:str = Path(..., description='ID on the patient in th DB', example='P002')):
    data = load_data()
    
    if patient_id in data:
        return data[patient_id]
    raise HTTPException(status_code=404, detail='patient not found')

@app.get('/sort')
def sort_patients(
    
    sort_by: str = Query(...,description='sort on the the basis of height , weight or bmi '), 
                  
    order: str = Query('asc', description='sort in assending or densending' )):
    
    valid_feilds = ['height','weight','bmi']
    
    if sort_by not in valid_feilds:
        raise HTTPException(status_code=404 , detail = f'inavlid field select from {valid_feilds}')
    
    if order not in ['asc','desc']:
        raise HTTPException(status_code=404, detail='inavlid filed selcti asc or desc')

    data = load_data()
    sort_order = True if order == 'desc' else False

    sorted_data = sorted(data.values(), key=lambda x: x.get(sort_by, 0), reverse=sort_order)

    return sorted_data

@app.post('/create')

def create_patient(patient:patient):
    
    data = load_data()
    
    if patient.id in data:
        raise HTTPException (status_code=404 , detail='patient already exists')
    data[patient.id]=patient.model_dump(exclude=['id'])
    
    save_data(data)
    
    return JSONResponse(status_code=201,content= {'message':' created successfully'})
    
