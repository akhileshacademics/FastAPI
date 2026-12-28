from ast import Return

from fastapi import FastAPI, HTTPException,Path, Query
from fastapi.responses import JSONResponse
import json
from pydantic import BaseModel,EmailStr,AnyUrl,Field,computed_field
from typing import List,Dict,Optional,Annotated,Literal

import pandas as pd
import pickle



with open('model.pkl' ,'rb') as f:
    model = pickle.load(f)
    

app = FastAPI()

tier_1_cities = ["Mumbai", "Delhi", "Bangalore", "Chennai", "Kolkata", "Hyderabad", "Pune"]
tier_2_cities = [
        "Jaipur", "Chandigarh", "Indore", "Lucknow", "Patna", "Ranchi", "Visakhapatnam", "Coimbatore",
        "Bhopal", "Nagpur", "Vadodara", "Surat", "Rajkot", "Jodhpur", "Raipur", "Amritsar", "Varanasi",
        "Agra", "Dehradun", "Mysore", "Jabalpur", "Guwahati", "Thiruvananthapuram", "Ludhiana", "Nashik",
        "Allahabad", "Udaipur", "Aurangabad", "Hubli", "Belgaum", "Salem", "Vijayawada", "Tiruchirappalli",
        "Bhavnagar", "Gwalior", "Dhanbad", "Bareilly", "Aligarh", "Gaya", "Kozhikode", "Warangal",
        "Kolhapur", "Bilaspur", "Jalandhar", "Noida", "Guntur", "Asansol", "Siliguri"]

class UserInput(BaseModel):
    age: Annotated[int, ..., Field(gt=0,lt=120 , description='age of user')]
    weight:  Annotated[float, ..., Field(gt=0,lt=120 , description='weight of user')]
    height: Annotated[float, ..., Field(gt=0,lt=120 , description='height of user')]
    income_lpa: Annotated[float, ..., Field(gt=0,lt=120 , description='income of user in lpa')]
    smoker: Annotated[bool, ..., Field( description='income of user in lpa')]
    city: Annotated[str, ..., Field( description='income of user in lpa')]
    occupation: Annotated[Literal['retired', 'freelancer', 'student', 'government_job',
       'business_owner', 'unemployed', 'private_job'], ..., Field(description='income of user in lpa')]
    
    
    @computed_field
    @property
    def bmi (self)->float:
        bmi= round(self.weight/(self.height**2),2)
        return bmi
    
    @computed_field
    @property
    def life_risk(self) ->str:
        if self.smoker and self.bmi >30:
            return "high"
        if self.smoker or self.bmi >27:
            return "medium"
        else:
            return "low"
    
    @computed_field
    @property
    
    def age_group(self)-> str:
        if self.age <25:
            return "young"
        elif self.age <45:
            return "adult"
        elif self.age <60:
            return "middle aged"
        return "senior"
    
    @computed_field
    @property 
    
    
    def city_(self)->int:
        if self.city in tier_1_cities:
            return 1
        elif self.city in tier_2_cities:
            return 2
        else :return 3



@app.post('/predict')

def predict_premium(data:UserInput):
    
    input_data=pd.DataFrame([{
        'bmi':data.bmi,
        'age_group':data.age_group,
        'life_risk':data.life_risk,
        'city_tier':data.city_,
        'income_lpa':data.income_lpa,
        'occupation':data.occupation
    }])
    
    prediction= model.predict(input_data)[0]
    return JSONResponse (status_code=200,content={'predicted_category':prediction})
    
    