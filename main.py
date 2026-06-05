# first import the FASTAPI,path,httpextension

from fastapi import FastAPI, Path, HTTPException, Query
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, computed_field
# literal is used to use only specific values for a feild.
from typing import Annotated, Literal, Optional
import json
app = FastAPI()  # create an object name app

# data validation for POST method using pydantic model


class Patient(BaseModel):
    id: Annotated[str,
                  Field(..., description="Unique identifier for the patient", example="P001")]
    name: Annotated[str,
                    Field(..., description="Full name of the patient", example="John Doe")]
    city: Annotated[str,
                    Field(..., description="City of the paitent", example="New York")]
    age: Annotated[int, Field(..., gt=0, lt=120)]
    gender: Annotated[Literal["Male", "Female", "Others"],
                      Field(..., description="Gender of the patient")]
    height: Annotated[float, Field(..., gt=0,
                                   description="Height of the patient in m", example=1.67)]
    weight: Annotated[float, Field(..., gt=0,
                                   description="Weight of the patient in kg", example=70.2)]

    @computed_field
    @property
    def bmi(self) -> float:
        bmi = round(self.weight / (self.height ** 2), 2)
        return bmi

    @computed_field
    @property
    def verdict(self) -> str:
        if self.bmi < 18.5:
            return "Underweight"
        elif 18.5 <= self.bmi < 25:
            return "Normal weight"
        elif 25 <= self.bmi < 30:
            return "Overweight"
        else:
            return "Obese"


# this pydantic model is for to update the paitent data
class UpdatePatient(BaseModel):
    name: Annotated[Optional[str], Field(default=None)]
    city: Annotated[Optional[str], Field(default=None)]
    age: Annotated[Optional[int], Field(default=None, gt=0, lt=120)]
    gender: Annotated[Optional[Literal["Male",
                                       "Female", "Others"]], Field(default=None)]
    height: Annotated[Optional[float], Field(default=None, gt=0)]
    weight: Annotated[Optional[float], Field(default=None, gt=0)]


# this function is used to load the JSON file with the patients informations


def fetch_data():
    with open('patients.json', 'r') as f:
        data = json.load(f)
    return data


# this function is uded for saving the data to the JSON file

def save_data(data):
    with open('patients.json', 'w') as f:
        json.dump(data, f)

# creating a route using "get" method which means retriving something,It works as R in CURD operation


@app.get('/')
# a function that returns a dictionary.
def hello():
    return ({'message': 'Patient Management API'})


@app.get('/about')
def about():
    return ({'message': 'This is my first API work where I try to make a fully functional API'})

# another endpoint as get method to get the data


@app.get('/view')
def view():
    p_data = fetch_data()

    return p_data


# a route to fetch a particular data-Path Paremeter concept

@app.get('/paitent/{paitent_id}')
def view_paitent(paitent_id: str = Path(..., description='This route requires a Paitent ID from DB', example='P001')):
    data = fetch_data()
    if paitent_id in data:
        return data[paitent_id]
    else:
        raise HTTPException(status_code=404, detail="Paitent ID not found")


# creating another end point for sorting the paitent with query parameter,
# here by ... means this var(sort_by) is required and order is optional and by default it is in ascding order

@app.get('/sort')
def sort_paitent(sort_by: str = Query(..., description='Sort paitent by weight,height or bmi'), order: str = Query('asc', description='Order by asc or desc')):

    valid_fields = ['height', 'weight', 'bmi']
# this is for error and exception handling
    if sort_by not in valid_fields:
        raise HTTPException(
            status_code=404, detail=f'Invalid Field, Choose from {valid_fields}')

    valid_order = ['asc', 'desc']
# this is for error and exception handling
    if order not in valid_order:
        raise HTTPException(
            status_code=404, detail=f'Invalid Order, Choose from {valid_order}')

    data = fetch_data()
    sort_order = True if order == "desc" else False
    sorted_data = sorted(data.values(), key=lambda x: x.get(
        sort_by, 0), reverse=sort_order)

    return sorted_data


# post methods for creating new paitent data
@app.post("/create")
# here paitent is the variable and it's type is Patient which is a pydantic model
def create_patient(patient: Patient):
    # loading exsiting data
    data = fetch_data()
    # checking if the paitent id is exists in data
    if patient.id in data:
        raise HTTPException(
            status_code=400, detail="Patient ID already exists")

    # if not exists then add the new paitent data to the existing data
    data[patient.id] = patient.model_dump(exclude=['id'])

    save_data(data)
    return JSONResponse(status_code=201, content={"message": "Patient created successfully", "patient_id": patient.id})


# put method for updating the paitent data
@app.put("/update/{patient_id}")
def update_patient(patient_id: str, update_data: UpdatePatient):
    data = fetch_data()
    if patient_id not in data:
        raise HTTPException(status_code=404, detail="Patient ID not found")

    # getting the existing data of the paitent
    patient_data = data[patient_id]

    # making the pydantic object into dictionary
    # unset true means only provided data will be in the dict
    update_dict = update_data.model_dump(exclude_unset=True)

    # updating the existing data with the new data
    for key, value in update_dict.items():
        patient_data[key] = value

    # existing info -> pydantic object -> new bmi and verdict
    # We do not store `id` inside the record, so use the path param directly.
    patient_obj = Patient(id=patient_id, **patient_data)

    # pydantic object to dict with new bmi and verdict
    updated_patient_dict = patient_obj.model_dump(exclude=['id'])

    # adding the dict to the existing data with the same patient id
    data[patient_id] = updated_patient_dict

    # saving the updated data to the JSON file
    save_data(data)
    return {"message": "Patient updated successfully", "patient_id": patient_id}


# delete method for deleting the paitent data
@app.delete("/delete/{patient_id}")
def delete_patient(patient_id: str):
    data = fetch_data()
    if patient_id not in data:
        raise HTTPException(status_code=404, detail="Patient ID not found")

    # deleting the paitent data from the existing data
    del data[patient_id]

    # saving the updated data to the JSON file
    save_data(data)
    return {"message": "Patient deleted successfully", "patient_id": patient_id}
