from fastapi import FastAPI, HTTPException,Path, Query
import json

app = FastAPI()

def load_data():
    with open('patients.json', 'r') as f:
        data = json.load(f)
    
    return data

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
